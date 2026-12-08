"""Diz quanto o áudio de B está atrasado em relação ao de A (para saber se dois brutos são a mesma gravação).
Uso: python3 alinhar_audio.py <video_A> <video_B>   (precisa de ffmpeg e numpy)"""
import subprocess, sys
import numpy as np

def pcm(f):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', '8000', '-f', 's16le', '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, '<i2').astype(float)

a, b = pcm(sys.argv[1]), pcm(sys.argv[2])
n = 1 << int(np.ceil(np.log2(len(a) + len(b))))
c = np.fft.irfft(np.fft.rfft(a, n) * np.conj(np.fft.rfft(b, n)), n)
k = int(np.argmax(c)); k = k if k < n // 2 else k - n
sim = c.max() / np.sqrt((a * a).sum() * (b * b).sum())
print(f"atraso: {k / 8000:.3f} s | semelhança: {sim:.2f} (1.00 = mesmo áudio)")
