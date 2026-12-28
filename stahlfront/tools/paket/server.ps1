# Kleiner Webserver fuer "Kommando & Kontrolle". Kein Internet noetig, keine Administratorrechte.
# Liefert den Spielordner aus und bietet unter /sig einen Briefkasten fuer den Heimnetz-Mehrspieler.
# Wird von "Spielen (Windows).bat" gestartet. Fenster schliessen beendet den Server.
# Windows fragt beim ersten Start evtl. nach der Firewall: "Zugriff zulassen" (privates Netzwerk) erlaubt Heimnetz-Spiele.
$ErrorActionPreference = 'Stop'
$root = [IO.Path]::GetFullPath((Split-Path -Parent $PSScriptRoot))
$types = @{ '.html'='text/html; charset=utf-8'; '.js'='text/javascript; charset=utf-8'; '.json'='application/json; charset=utf-8';
  '.webmanifest'='application/manifest+json'; '.png'='image/png'; '.jpg'='image/jpeg'; '.mp3'='audio/mpeg'; '.woff2'='font/woff2'; '.css'='text/css';
  '.txt'='text/plain; charset=utf-8'; '.ico'='image/x-icon' }
$listener = $null
foreach ($p in 8765..8785) {
  try { $l = [System.Net.Sockets.TcpListener]::new([System.Net.IPAddress]::Any, $p); $l.Start(); $listener = $l; $port = $p; break } catch { }
}
if (-not $listener) { Write-Host 'Kein freier Port gefunden (8765-8785).'; Read-Host 'Enter zum Beenden'; exit 1 }
$ips = @()
try { $ips = @([System.Net.Dns]::GetHostAddresses([System.Net.Dns]::GetHostName()) | Where-Object { $_.AddressFamily -eq 'InterNetwork' -and -not $_.ToString().StartsWith('127.') } | ForEach-Object { $_.ToString() }) } catch { }
$box = [hashtable]::Synchronized(@{})

$worker = {
  param($listener, $root, $box, $types, $ips)
  $enc = [Text.Encoding]::UTF8
  function Send($s, [int]$code, [string]$ctype, [byte[]]$body, [string]$extra) {
    $reason = @{200='OK';204='No Content';400='Bad Request';404='Not Found';413='Too Large'}[$code]
    $h = "HTTP/1.1 $code $reason`r`nContent-Length: $($body.Length)`r`nConnection: close`r`nAccess-Control-Allow-Origin: *`r`nAccess-Control-Allow-Methods: GET, POST, OPTIONS`r`nAccess-Control-Allow-Headers: Content-Type`r`nAccess-Control-Allow-Private-Network: true`r`n"
    if ($ctype) { $h += "Content-Type: $ctype`r`n" }
    if ($extra) { $h += $extra }
    $hb = [Text.Encoding]::ASCII.GetBytes($h + "`r`n")
    $s.Write($hb, 0, $hb.Length)
    if ($body.Length -gt 0) { $s.Write($body, 0, $body.Length) }
  }
  while ($true) {
    try { $c = $listener.AcceptTcpClient() } catch { break }
    try {
      $c.ReceiveTimeout = 5000; $c.SendTimeout = 15000
      $s = $c.GetStream()
      $buf = New-Object byte[] 16384; $ms = New-Object IO.MemoryStream; $end = -1
      while ($end -lt 0 -and $ms.Length -lt 65536) {
        $n = $s.Read($buf, 0, $buf.Length); if ($n -le 0) { break }
        $ms.Write($buf, 0, $n); $end = [Text.Encoding]::ASCII.GetString($ms.ToArray()).IndexOf("`r`n`r`n")
      }
      if ($end -lt 0) { continue }
      $arr = $ms.ToArray()
      $lines = [Text.Encoding]::ASCII.GetString($arr, 0, $end) -split "`r`n"
      $first = $lines[0] -split ' '; $method = $first[0]; $target = $first[1]
      $len = 0; foreach ($ln in $lines) { if ($ln -match '^(?i)content-length:\s*(\d+)') { $len = [int]$matches[1] } }
      if ($len -gt 262144) { Send $s 413 'text/plain' ([byte[]]@()) ''; continue }
      $body = New-Object byte[] $len; $have = [Math]::Min($len, $arr.Length - $end - 4)
      if ($have -gt 0) { [Array]::Copy($arr, $end + 4, $body, 0, $have) }
      while ($have -lt $len) { $n = $s.Read($body, $have, $len - $have); if ($n -le 0) { break }; $have += $n }
      $qi = $target.IndexOf('?'); $path = $target; $q = @{}
      if ($qi -ge 0) { $path = $target.Substring(0, $qi); foreach ($kv in $target.Substring($qi + 1).Split('&')) { $e = $kv.Split('=', 2); if ($e.Length -eq 2) { $q[$e[0]] = [Uri]::UnescapeDataString($e[1]) } else { $q[$e[0]] = '' } } }
      if ($method -eq 'OPTIONS') { Send $s 204 '' ([byte[]]@()) ''; continue }
      if ($path -eq '/sig') {
        $nc = "Cache-Control: no-store`r`n"
        if ($method -eq 'POST') {
          $txt = $enc.GetString($body)
          if ($txt -notmatch '^\{"to":"([^"]*)"') { Send $s 400 'application/json' ($enc.GetBytes('{"error":"kaputt"}')) $nc; continue }
          $key = $q['room'] + '|' + $matches[1]
          [Threading.Monitor]::Enter($box.SyncRoot)
          try { if (-not $box.ContainsKey($key)) { $box[$key] = New-Object System.Collections.ArrayList }; [void]$box[$key].Add($txt); while ($box[$key].Count -gt 500) { $box[$key].RemoveAt(0) } }
          finally { [Threading.Monitor]::Exit($box.SyncRoot) }
          Send $s 200 'application/json' ($enc.GetBytes('{"ok":true}')) $nc; continue
        }
        if ($q.ContainsKey('info')) { $j = '{"ips":[' + (($ips | ForEach-Object { '"' + $_ + '"' }) -join ',') + ']}'; Send $s 200 'application/json' ($enc.GetBytes($j)) $nc; continue }
        $key = $q['room'] + '|' + $q['me']; $out = @()
        [Threading.Monitor]::Enter($box.SyncRoot)
        try { if ($box.ContainsKey($key)) { $out = @($box[$key].ToArray()); $box.Remove($key) } }
        finally { [Threading.Monitor]::Exit($box.SyncRoot) }
        Send $s 200 'application/json' ($enc.GetBytes('[' + ($out -join ',') + ']')) $nc; continue
      }
      $rel = [Uri]::UnescapeDataString($path).TrimStart('/'); if ($rel -eq '') { $rel = 'index.html' }
      $full = [IO.Path]::GetFullPath((Join-Path $root $rel))
      if ($full.StartsWith($root + [IO.Path]::DirectorySeparatorChar) -and [IO.File]::Exists($full)) {
        $ext = [IO.Path]::GetExtension($full).ToLower()
        $ct = 'application/octet-stream'; if ($types.ContainsKey($ext)) { $ct = $types[$ext] }
        $cc = "Cache-Control: max-age=3600`r`n"; if ($ext -eq '.html' -or $ext -eq '.json' -or $ext -eq '.js') { $cc = "Cache-Control: no-cache`r`n" }
        $bytes = [byte[]]@(); if ($method -ne 'HEAD') { $bytes = [IO.File]::ReadAllBytes($full) }
        Send $s 200 $ct $bytes $cc
      } else { Send $s 404 'text/plain' ($enc.GetBytes('nicht gefunden')) '' }
    } catch { } finally { try { $c.Close() } catch { } }
  }
}

$pool = [RunspaceFactory]::CreateRunspacePool(1, 8); $pool.Open()
$jobs = @()
for ($i = 0; $i -lt 8; $i++) {
  $ps = [PowerShell]::Create(); $ps.RunspacePool = $pool
  [void]$ps.AddScript($worker).AddArgument($listener).AddArgument($root).AddArgument($box).AddArgument($types).AddArgument($ips)
  $jobs += , @($ps, $ps.BeginInvoke())
}
$url = "http://localhost:$port/index.html"
Write-Host ''
Write-Host '  KOMMANDO & KONTROLLE laeuft.'
Write-Host "  Adresse: $url"
foreach ($ip in $ips) { Write-Host "  Im Heimnetz erreichbar unter: ${ip}:$port" }
Write-Host '  Dieses Fenster offen lassen, solange gespielt wird. Schliessen beendet den Server.'
Write-Host ''
if ($args -notcontains '-nobrowser') { try { Start-Process $url } catch { Write-Host "  Bitte im Browser oeffnen: $url" } }
try { while ($true) { Start-Sleep -Seconds 1 } } finally { $listener.Stop(); $pool.Close() }
