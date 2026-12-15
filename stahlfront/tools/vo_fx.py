#!/usr/bin/env python3
"""Funk- und Kriegsklang für die Sprachaufnahmen.

Liest die unbearbeiteten Aufnahmen aus tools/vo_raw/<id>.ogg und schreibt assets/vo/<id>.mp3.
Dabei kommen je nach Sprecher Funkfilter, Verzerrung, Tonhöhe und Hall dazu, und darunter liegt
eine Klangschicht aus Funkrauschen, fernem Geschützdonner oder (bei Vael) einem tiefen Dröhnen.
Weil die Rohaufnahmen erhalten bleiben, lässt sich der Klang hier jederzeit neu abmischen,
ohne die Sprach-API erneut zu bemühen:  python3 tools/vo_fx.py   (alle)  oder  ... <id> <id>
"""
import json, os, subprocess, sys, zlib

B = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW = os.path.join(B, 'tools', 'vo_raw')
OUT = os.path.join(B, 'assets', 'vo')
SR = 32000
BED = float(os.environ.get('VO_BED', '0.14'))  # Lautstärke der Hintergrundschicht relativ zur Stimme

RADIO = 'highpass=f=260,lowpass=f=3900,acompressor=threshold=0.1:ratio=5:attack=4:release=80:makeup=2'
VOICE = {
    # Generalin: klarer Funkklang, leicht gestrafft
    'voss': 'rubberband=tempo=1.03,' + RADIO,
    'reker': 'rubberband=tempo=1.04,' + RADIO,
    'lind': RADIO,
    # Vael: (ElevenLabs-Stimme ist schon tief) nur leicht tiefer, gedoppelt, mit Hall; klingt eher aus dem Inneren eines Raumes als aus dem Funkgerät
    'vael': 'rubberband=pitch=0.95:tempo=0.97,highpass=f=55,lowpass=f=5200,'
            'chorus=0.6:0.9:45|70:0.45|0.35:0.3|0.5:1.5|2.1,'
            'aecho=0.8:0.75:110|290|520:0.4|0.28|0.18,'
            'acompressor=threshold=0.1:ratio=5:attack=8:release=120:makeup=2,volume=1.3',
    # Ansagestimme im Gefecht: klar, nah, leicht technisch
    'ann': 'highpass=f=120,lowpass=f=8000,aecho=0.6:0.4:12:0.18,acompressor=threshold=0.1:ratio=4:attack=3:release=60:makeup=2',
    # AURA: zügig, klar und modern, mit feinem digitalem Schimmer
    'aura': 'rubberband=tempo=1.22,highpass=f=140,lowpass=f=10000,equalizer=f=4200:t=q:w=1.2:g=3,'
            'aecho=0.85:0.35:7|13:0.22|0.12,acompressor=threshold=0.12:ratio=4:attack=3:release=60:makeup=2',
    # AURA nach dem Verrat: etwas tiefer und langsamer, nah und trocken im Bass, mit kaltem metallischem Nachhall
    'aura_evil': 'rubberband=pitch=0.93:tempo=1.08,highpass=f=80,lowpass=f=9500,equalizer=f=180:t=q:w=1:g=3,'
                 'equalizer=f=5200:t=q:w=1.5:g=2,flanger=delay=1.5:depth=1.2:regen=-20:width=50:speed=0.15,'
                 'aecho=0.8:0.55:11|37|83:0.32|0.2|0.12,acompressor=threshold=0.12:ratio=4:attack=3:release=80:makeup=2',
    # U-Boot-Kapitän: enger Bordlautsprecher
    'falk': 'rubberband=tempo=1.02,highpass=f=300,lowpass=f=3400,aecho=0.7:0.3:6:0.2,acompressor=threshold=0.1:ratio=5:attack=4:release=80:makeup=2',
    'oddrun': 'rubberband=tempo=1.04,' + RADIO,
}

def bed(spk, dur, seed):
    """Hintergrund-Filtergraph-Teile (Eingänge werden über anoisesrc/aevalsrc erzeugt)."""
    d = f'{dur:.2f}'
    off = (seed % 997) / 97.0
    static = (f'anoisesrc=c=pink:a=0.5:d={d}:r={SR}:seed={seed % 100000},bandpass=f=1900:width_type=h:w=2600,'
              f'tremolo=f=6.5:d=0.35,volume={4.0 if spk != "aura" else 1.2}')
    # Funkrauschen und Kriegsgeräusche sind auf Wunsch abgeschaltet; nur Vael behält seine Klangschicht.
    if spk != 'vael':
        return []
    parts = [static]
    if spk in ('voss', 'reker', 'lind'):
        # fernes Grollen und Einschläge in unregelmäßigem Takt
        parts.append(f'anoisesrc=c=brown:a=0.9:d={d}:r={SR}:seed={(seed * 7) % 100000},lowpass=f=110,'
                     f'tremolo=f=0.23:d=0.8,volume=0.55')
        parts.append(f"aevalsrc='(random(0)*2-1)*exp(-3.2*mod(t+{off:.2f},4.7))*lt(mod(t+{off:.2f},4.7),1.6)"
                     f"+(random(1)*2-1)*0.6*exp(-4*mod(t+{off * 1.7:.2f},7.3))*lt(mod(t+{off * 1.7:.2f},7.3),1.2)':"
                     f's={SR}:d={d},lowpass=f=140,lowpass=f=140,volume=1.4')
    if spk == 'vael':
        # tiefes, schwebendes Dröhnen mit leisem, unheimlichem Oberton
        parts.append(f"aevalsrc='0.30*sin(2*PI*41.2*t)+0.22*sin(2*PI*61.7*t+sin(2*PI*0.11*t))"
                     f"+0.05*sin(2*PI*329.6*t)*(0.5+0.5*sin(2*PI*0.07*t))':s={SR}:d={d},"
                     f'tremolo=f=0.17:d=0.5,volume=0.5')
        parts.append(f'anoisesrc=c=brown:a=0.7:d={d}:r={SR}:seed={(seed * 3) % 100000},lowpass=f=80,volume=0.35')
    return parts

def process(i, spk):
    src = os.path.join(RAW, i + '.ogg')
    if not os.path.exists(src):
        return False
    dur = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', src],
                               capture_output=True, text=True, check=True).stdout.strip())
    pre, post = (0.03, 0.08) if spk == 'ann' else (0.15, 0.25)
    tot = pre + dur / (0.97 if spk == 'vael' else 1.22 if spk == 'aura' else 1.08 if spk == 'aura_evil' else 1.0) + post + (0.8 if spk == 'vael' else 0)
    seed = zlib.crc32(i.encode())
    beds = bed(spk, tot, seed)
    fc = [f'[0:a]aresample={SR},{VOICE.get(spk, RADIO)},adelay={int(pre * 1000)},apad=whole_dur={tot:.2f}[v]']
    names = ['[v]']
    for k, b in enumerate(beds):
        fc.append(f'{b},volume={BED}[b{k}]'); names.append(f'[b{k}]')
    # Funkknacken am Anfang und Ende (abgeschaltet)
    if False:
        fc.append(f"aevalsrc='(random(0)*2-1)*0.35*(lt(t,0.07)+between(t,{tot - 0.12:.2f},{tot - 0.05:.2f}))':s={SR}:d={tot:.2f},highpass=f=900[k]")
        names.append('[k]')
    fc.append(''.join(names) + f'amix=inputs={len(names)}:normalize=0:duration=first,alimiter=limit=0.9,'
              f'afade=t=in:d=0.04,afade=t=out:st={tot - 0.08:.2f}:d=0.08[o]')
    out = os.path.join(OUT, i + '.mp3')
    subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-i', src, '-filter_complex', ';'.join(fc), '-map', '[o]',
                    '-ac', '1', '-ar', str(SR), '-codec:a', 'libmp3lame', '-q:a', '5', out], check=True)
    return True

def main():
    lines = json.load(open(os.path.join(OUT, 'lines.json'), encoding='utf-8'))
    only = set(sys.argv[1:]); n = 0
    for l in lines:
        if only and l['id'] not in only: continue
        from gen_vo import voice_of
        if process(l['id'], voice_of(l)): n += 1
    print(n, 'Aufnahmen abgemischt')

if __name__ == '__main__':
    main()
