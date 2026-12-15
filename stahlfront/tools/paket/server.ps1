# Kleiner Webserver fuer "Kommando & Kontrolle" (nur auf diesem PC erreichbar, kein Internet noetig).
# Wird von "Spielen (Windows).bat" gestartet. Fenster schliessen beendet das Spiel-Server.
$ErrorActionPreference = 'Stop'
$root = Split-Path -Parent $PSScriptRoot
$types = @{ '.html'='text/html; charset=utf-8'; '.js'='text/javascript; charset=utf-8'; '.json'='application/json; charset=utf-8';
  '.webmanifest'='application/manifest+json'; '.png'='image/png'; '.jpg'='image/jpeg'; '.mp3'='audio/mpeg'; '.css'='text/css';
  '.txt'='text/plain; charset=utf-8'; '.ico'='image/x-icon' }
$listener = $null
foreach ($port in 8765..8785) {
  try { $l = New-Object System.Net.HttpListener; $l.Prefixes.Add("http://localhost:$port/"); $l.Start(); $listener = $l; break } catch { }
}
if (-not $listener) { Write-Host 'Kein freier Port gefunden (8765-8785).'; Read-Host 'Enter zum Beenden'; exit 1 }
$url = "http://localhost:$port/index.html"
Write-Host ''
Write-Host '  KOMMANDO & KONTROLLE laeuft.'
Write-Host "  Adresse: $url"
Write-Host '  Dieses Fenster offen lassen, solange du spielst. Schliessen beendet den Server.'
Write-Host ''
try { Start-Process $url } catch { Write-Host "  Bitte im Browser oeffnen: $url" }
while ($listener.IsListening) {
  try {
    $ctx = $listener.GetContext()
    $rel = [Uri]::UnescapeDataString($ctx.Request.Url.AbsolutePath).TrimStart('/')
    if ($rel -eq '') { $rel = 'index.html' }
    $full = [IO.Path]::GetFullPath((Join-Path $root $rel))
    $res = $ctx.Response
    if ($full.StartsWith($root) -and (Test-Path -LiteralPath $full -PathType Leaf)) {
      $ext = [IO.Path]::GetExtension($full).ToLower()
      $res.ContentType = $(if ($types.ContainsKey($ext)) { $types[$ext] } else { 'application/octet-stream' })
      $res.AddHeader('Cache-Control', 'no-cache')
      $bytes = [IO.File]::ReadAllBytes($full)
      $res.ContentLength64 = $bytes.Length
      $res.OutputStream.Write($bytes, 0, $bytes.Length)
    } else { $res.StatusCode = 404 }
    $res.OutputStream.Close()
  } catch { }
}
