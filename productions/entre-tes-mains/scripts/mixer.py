#!/usr/bin/env python3
"""Mix « Entre tes mains » (TechStein) — voix de la prière + instrumental « Whatever You Like ».

Demande : du LOURD. Réglages :
- voix de la prière : high-pass 100 Hz (voix nette, instruments graves de la source atténués),
- instrumental : high-pass 30 Hz, low-pass 17,5 kHz, plaque de basse (58 Hz +3,5 dB, 110 Hz +2 dB),
  sidechainé sous la voix (relèvement automatique pendant les phrases),
- normalisation loudness sur -13 LUFS intégré, alimiter plafond -1,0 dBTP.

Sources retrouvées par MOTIF (§3.3) : aucun nom de crédit ne sort de ce script.
Sortie : audio/master-entre-tes-mains.wav (48 kHz stéréo, 16 bit).
"""
import glob, pathlib, re, subprocess, sys, tempfile

BASE = pathlib.Path(__file__).resolve().parents[1]
RACINE = BASE.parents[1]
sys.path.insert(0, str(BASE / 'scripts'))
from moteur import FF  # noqa: E402  (imageio-ffmpeg)

SR = 48000
TARGET_LUFS = -13.0
TP_LIMIT = 0.871          # ~ -1,2 dBFS : marge pour l'encodage AAC du clip


def ff(*a, capture=True):
    return subprocess.run([FF, '-hide_banner', '-v', 'error', *a],
                          capture_output=True, text=True, errors='replace').stderr if capture \
        else subprocess.run([FF, '-hide_banner', *a])


def trouver(motif, exclude=()):
    hits = [p for p in glob.glob(str(RACINE / motif)) if not any(x in p for x in exclude)]
    if not hits:
        raise SystemExit(f'source introuvable : motif {motif!r}')
    return hits[0]


def duree(fichier):
    out = subprocess.run([FF, '-hide_banner', '-i', fichier], capture_output=True, text=True, errors='replace').stderr
    m = re.search(r'Duration: (\d+):(\d+):([\d.]+)', out)
    h, mi, s = m.groups()
    return int(h) * 3600 + int(mi) * 60 + float(s)


def mesurer(fichier):
    out = subprocess.run([FF, '-hide_banner', '-i', fichier, '-af', 'ebur128=peak=true', '-f', 'null', '-'],
                         capture_output=True, text=True, errors='replace').stderr
    lufs = [float(x) for x in re.findall(r'I:\s+(-?[\d.]+) LUFS', out)]
    peak = [float(x) for x in re.findall(r'Peak:\s+(-?[\d.]+) dBFS', out)]
    return (lufs[-1] if lufs else None), (peak[-1] if peak else None)


def main():
    tmp = pathlib.Path(tempfile.mkdtemp(prefix='mix-'))
    priere = trouver('Entre tes mains.mp3')
    instr = trouver('T.I.*Whatever*Instrumental*.mp3')
    print('prière      :', priere)
    print('instrumental:', instr)

    d_pri = duree(priere)
    d_ins = duree(instr)
    print(f'durées : prière {d_pri:.3f} s | instrumental {d_ins:.3f} s')

    # 1) décodage
    wav_pri = tmp / 'prière.wav'
    wav_ins = tmp / 'instr.wav'
    ff('-y', '-i', priere, '-vn', '-ar', str(SR), '-ac', '2', str(wav_pri))
    ff('-y', '-i', instr, '-vn', '-ar', str(SR), '-ac', '2', str(wav_ins))

    # 2) mix : voix + instrumental sidechainé, avec plaque de basse
    fc = (
        '[0:a]highpass=f=100,volume=0.95,asplit=2[voc][sc];'
        '[1:a]highpass=f=30,lowpass=f=17500,'
        'equalizer=f=58:t=q:w=1.1:g=3.5,equalizer=f=110:t=q:w=1.1:g=2.0,volume=1.0[ins];'
        '[ins][sc]sidechaincompress=threshold=0.045:ratio=4:attack=18:release=260:makeup=1[duck];'
        '[voc][duck]amix=inputs=2:duration=first:dropout_transition=0:normalize=0,'
        f'afade=t=in:st=0:d=0.4,afade=t=out:st={d_pri - 2.5:.3f}:d=2.5,'
        'alimiter=limit={TP_LIMIT}:level=false[out]'
    ).format(TP_LIMIT=TP_LIMIT, d_pri=d_pri)
    mix = tmp / 'mix-brut.wav'
    ff('-y', '-i', str(wav_pri), '-i', str(wav_ins), '-filter_complex', fc,
       '-map', '[out]', '-t', f'{d_pri:.3f}', '-ar', str(SR), '-ac', '2', str(mix))

    # 3) normalisation loudness sur la cible, en deux passes (mesure puis gain)
    lufs, tp = mesurer(mix)
    if lufs is None:
        raise SystemExit('mesure ebur128 impossible')
    gain = TARGET_LUFS - lufs
    gain = max(gain, -6.0)          # on ne scinde pas la voix plus que nécessaire
    print(f'mix brut : {lufs:.2f} LUFS / {tp if tp is not None else float("nan"):.2f} dBTP -> gain {gain:+.2f} dB')
    master = BASE / 'audio' / 'master-entre-tes-mains.wav'
    master.parent.mkdir(parents=True, exist_ok=True)
    ff('-y', '-i', str(mix), '-af', f'volume={10 ** (gain / 20):.4f},alimiter=limit={TP_LIMIT}:level=false',
       '-ar', str(SR), '-ac', '2', '-c:a', 'pcm_s16le', str(master))

    lufs, tp = mesurer(master)
    print(f'MASTER : {lufs:.2f} LUFS / {tp if tp is not None else float("nan"):.2f} dBTP | {master} | {master.stat().st_size // 1024} Ko')
    print(f'durée décodée : {duree(str(master)):.3f} s')


if __name__ == '__main__':
    main()
