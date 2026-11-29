"""music.json for "Next day". A plain 4-bar loop that ignores the picture: one chord per bar (A-F#m-D-E), the same jazz kit
(kick and side stick), acoustic bass, harp and flute pattern in every bar, then one last chord on the end card. Nothing is timed
to a cut or a caption. Tempo and bar count come from audio/len.json. Render: python3 ../../kit/sound/sf_render.py music.json audio/band.wav"""
import json
L = json.load(open('audio/len.json')); BPM = L['BPM']; DUR = L['DUR']; NB = L['NB']; B = 60 / BPM; BAR = 4 * B
CH = {'A': [45, 52, 57, 61], 'F#m': [42, 49, 54, 57], 'D': [38, 50, 54, 57], 'E': [40, 52, 56, 59]}
ROOT = {'A': 33, 'F#m': 30, 'D': 26 + 12, 'E': 28}
LOOP = ['A', 'F#m', 'D', 'E']
MEL = {'A': [(0, 76), (2, 73)], 'F#m': [(0, 73), (2, 69)], 'D': [(0, 74), (2, 78)], 'E': [(0, 76), (2, 71)]}
harp, flute, bass, kit = [], [], [], []
R = lambda x: round(x, 4)
for n in range(NB):
    ch = LOOP[n % 4]; t0 = n * BAR
    for b in range(4):
        t = t0 + b * B
        notes = [k + 12 for k in (CH[ch] if b % 2 == 0 else CH[ch][1:])]
        for j, k in enumerate(notes): harp.append([R(t + 0.03 * j), k, B * 1.2, 60 if b == 0 else 48])
        bass.append([R(t), ROOT[ch] + (7 if b == 2 else 0), B * 0.85, 76 if b == 0 else 62])
        kit.append([R(t), 36 if b % 2 == 0 else 37, 0.2, 66 if b % 2 == 0 else 52])
        kit.append([R(t), 42, 0.1, 36]); kit.append([R(t + B / 2), 42, 0.1, 26])
    for b, k in MEL[ch]: flute.append([R(t0 + b * B), k, B * 1.7, 44])
END = NB * BAR
for j, k in enumerate(CH['A']):
    harp.append([R(END + 0.03 * j), k, 2.8, 120]); harp.append([R(END + 0.03 * j), k + 12, 2.8, 122]); harp.append([R(END + 0.03 * j + 0.1), k + 24, 2.6, 104])
bass.append([R(END), 33, 2.6, 124]); bass.append([R(END), 45, 2.6, 118]); kit.append([R(END), 36, 0.2, 108])
for k in (69, 73, 76): flute.append([R(END), k, 2.4, 96])
spec = {'bpm': BPM, 'dur': DUR, 'tracks': [
    {'name': 'harp', 'program': 46, 'sec': True, 'gain': 0.9, 'notes': harp},
    {'name': 'flute', 'program': 73, 'sec': True, 'gain': 0.45, 'notes': flute},
    {'name': 'acoustic bass', 'program': 32, 'sec': True, 'gain': 0.7, 'notes': bass},
    {'name': 'jazz kit', 'drums': True, 'program': 32, 'sec': True, 'gain': 0.7, 'notes': kit}]}
json.dump(spec, open('music.json', 'w')); print(BPM, NB, {t['name']: len(t['notes']) for t in spec['tracks']})
