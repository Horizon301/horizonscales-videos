"""audio/sfx.wav for "Up the ladder": only sounds the picture shows. His phone buzzing, and the ringback she hears on her two calls."""
import numpy as np, soundfile as sf, json, re
src = open('timeline.js').read(); DUR = float(re.search(r'DUR = ([\d.]+)', src).group(1))
RINGS = json.loads(re.search(r'RINGS = (\[\[.*?\]\])', src).group(1)); BUZZ = json.loads(re.search(r'BUZZ = (\[\[.*?\]\])', src).group(1))
SR = 44100; N = int(DUR * SR); out = np.zeros(N, dtype=np.float32)
def add(t, x, g): i = int(t * SR); x = x[:max(0, N - i)]; out[i:i + len(x)] += g * x
for a, b in RINGS:
    n = np.arange(int((b - a) * SR)) / SR
    add(a, (0.5 * np.sin(2 * np.pi * 440 * n) + 0.5 * np.sin(2 * np.pi * 480 * n)) * np.minimum(1, n / 0.02) * np.minimum(1, (b - a - n) / 0.05), 0.12)
for a, b in BUZZ:  # a phone on vibrate: 0.5 s on, 0.3 s off
    n = np.arange(int((b - a) * SR)) / SR; ph = n % 0.8
    gate = np.clip(ph / 0.02, 0, 1) * np.clip((0.5 - ph) / 0.04, 0, 1)
    tone = sum(np.sin(2 * np.pi * 165 * h * n) / h for h in (1, 2, 3, 4, 5)) * (0.75 + 0.25 * np.sin(2 * np.pi * 27 * n))
    add(a, tone * gate * np.minimum(1, (b - a - n) / 0.05), 0.16)
sf.write('audio/sfx.wav', np.stack([out, out], 1), SR); print('sfx ok')
