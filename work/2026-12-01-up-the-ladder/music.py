"""music.json for "Up the ladder". A plain 4-bar loop that ignores the picture: one chord per bar (Bb-Gm-Eb-F), the same brush kit,
acoustic bass, plucked strings and glockenspiel pattern in every bar, then one last chord on the end card. Nothing is timed to a
cut or a caption. Tempo and bar count come from audio/len.json. Render: python3 ../../kit/sound/sf_render.py music.json audio/band.wav"""
import json
L = json.load(open('audio/len.json')); BPM = L['BPM']; DUR = L['DUR']; NB = L['NB']; B = 60 / BPM; BAR = 4 * B
CH = {'Bb': [58, 62, 65, 70], 'Gm': [55, 58, 62, 67], 'Eb': [51, 58, 63, 67], 'F': [53, 57, 60, 65]}
ROOT = {'Bb': 34, 'Gm': 31, 'Eb': 39, 'F': 29}
LOOP = ['Bb', 'Gm', 'Eb', 'F']
MEL = {'Bb': [(0, 82), (2, 77)], 'Gm': [(0, 79), (2, 74)], 'Eb': [(0, 75), (2, 79)], 'F': [(0, 77), (2, 81)]}
pz, gl, bass, kit = [], [], [], []
R = lambda x: round(x, 4)
for n in range(NB):
    ch = LOOP[n % 4]; t0 = n * BAR
    for b in range(4):
        t = t0 + b * B
        for j, k in enumerate(CH[ch] if b % 2 == 0 else CH[ch][1:]): pz.append([R(t + 0.01 * j), k, B * 0.9, 60 if b == 0 else 48])
        bass.append([R(t), ROOT[ch] + (7 if b == 2 else 0), B * 0.85, 76 if b == 0 else 62])
        kit.append([R(t), 36 if b % 2 == 0 else 37, 0.2, 68 if b % 2 == 0 else 50])
        kit.append([R(t), 42, 0.1, 38]); kit.append([R(t + B / 2), 42, 0.1, 28])
    for b, k in MEL[ch]: gl.append([R(t0 + b * B), k, B * 1.5, 40])
END = NB * BAR
for j, k in enumerate(CH['Bb']): pz.append([R(END + 0.02 * j), k, 2.8, 124]); pz.append([R(END + 0.02 * j), k - 12, 2.8, 112])
bass.append([R(END), 34, 2.6, 124]); kit.append([R(END), 36, 0.2, 110]); gl.append([R(END), 82, 2.4, 100]); gl.append([R(END), 77, 2.4, 92]); gl.append([R(END), 74, 2.4, 92])
spec = {'bpm': BPM, 'dur': DUR, 'tracks': [
    {'name': 'pizzicato strings', 'program': 45, 'sec': True, 'gain': 0.9, 'notes': pz},
    {'name': 'glockenspiel', 'program': 9, 'sec': True, 'gain': 0.45, 'notes': gl},
    {'name': 'acoustic bass', 'program': 32, 'sec': True, 'gain': 0.7, 'notes': bass},
    {'name': 'brush kit', 'drums': True, 'program': 40, 'sec': True, 'gain': 0.7, 'notes': kit}]}
json.dump(spec, open('music.json', 'w')); print(BPM, NB, {t['name']: len(t['notes']) for t in spec['tracks']})
