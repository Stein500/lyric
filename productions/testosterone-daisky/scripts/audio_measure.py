#!/usr/bin/env python3
"""Mesures objectives du maître : durée, LUFS/crête (ebur128), structure par corrélation spectrale."""
import subprocess, wave, numpy as np, imageio_ffmpeg, os, json

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..', '..'))
FF = imageio_ffmpeg.get_ffmpeg_exe()
MASTER = None
for f in os.listdir(ROOT):
    if f.lower().endswith('.mp3') and 'testost' in f.lower():
        MASTER = os.path.join(ROOT, f)
assert MASTER, 'maître introuvable par motif'
WAV = '/tmp/testost_mono.wav'

def run(cmd):
    return subprocess.run(cmd, capture_output=True, text=True)

def wav_mono():
    run([FF, '-hide_banner', '-loglevel', 'error', '-y', '-i', MASTER,
         '-ac', '1', '-ar', '16000', '-c:a', 'pcm_s16le', WAV])
    w = wave.open(WAV, 'rb')
    sr = w.getframerate()
    x = np.frombuffer(w.readframes(w.getnframes()), dtype='<i2').astype(np.float32) / 32768
    return sr, x

def ebur128(path):
    r = run([FF, '-hide_banner', '-i', path, '-filter_complex', 'ebur128=peak=true', '-f', 'null', '-'])
    tail = r.stderr[-2500:]
    import re
    I = re.findall(r'I:\s*(-?[\d.]+) LUFS', tail)
    LRA = re.findall(r'LRA:\s*([\d.]+) LU', tail)
    PK = re.findall(r'Peak:\s*(-?[\d.]+) dBFS', tail)
    return {'I_LUFS': float(I[-1]) if I else None,
            'LRA_LU': float(LRA[-1]) if LRA else None,
            'true_peak_dBFS': float(PK[-1]) if PK else None}

def features(sr, x):
    win, hop = int(sr * 0.04), int(sr * 0.02)
    F = []
    for i in range(0, len(x) - win, hop):
        S = np.abs(np.fft.rfft(x[i:i+win] * np.hanning(win))) ** 2
        f = np.fft.rfftfreq(win, 1 / sr)
        edges = [60, 200, 500, 1000, 2000, 4000, 8000]
        F.append([np.log1p(1000 * S[(f >= a) & (f < b)].mean()) for a, b in zip(edges[:-1], edges[1:])])
    F = np.array(F)
    return (F - F.mean(0)) / (F.std(0) + 1e-9), np.arange(len(F)) * hop / sr

def hook_onsets(F, tt):
    """Détection des répétitions du refrain par template spectral (12,0 → 14,5 s)."""
    L = int(2.5 / 0.02)
    A = F[int(12.0 / 0.02):int(12.0 / 0.02) + L]
    sc = []
    for j in range(0, len(F) - L, 1):
        sc.append(((A * F[j:j+L]).mean(), tt[j]))
    peaks = []
    for k in range(1, len(sc) - 1):
        if sc[k][0] > sc[k-1][0] and sc[k][0] > sc[k+1][0] and sc[k][0] > 0.38:
            peaks.append((sc[k][1], sc[k][0]))
    res = []
    for t, c in sorted(peaks, key=lambda z: -z[1]):
        if all(abs(t - t2) > 8.0 for _, t2 in res):
            res.append((round(t, 2), round(c, 3)))
    return sorted(res)

if __name__ == '__main__':
    sr, x = wav_mono()
    F, tt = features(sr, x)
    res = {
        'duree_decodee_s': round(len(x) / sr, 3),
        'ebur128': ebur128(MASTER),
        'refrains_detectes_par_correlation': hook_onsets(F, tt),
        'tempo_bpm_source': 155,
    }
    print(json.dumps(res, ensure_ascii=False, indent=2))
