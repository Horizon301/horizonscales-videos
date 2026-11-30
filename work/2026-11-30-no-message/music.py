"""music.json for "No message". A plain 4-bar loop that ignores the picture: one chord per bar (Em-C-G-D), the same brush kit,
acoustic bass, jazz guitar and clarinet pattern in every bar, then one last chord on the end card. Nothing is timed to a
cut or a caption. Tempo and bar count come from audio/len.json. Render: python3 ../../kit/sound/sf_render.py music.json audio/band.wav"""
import json
L = json.load(open('audio/len.json')); BPM = L['BPM']; DUR = L['DUR']; NB = L['NB']; B = 60 / BPM; BAR = 4 * B
CH = {'G': [55, 59, 62, 67], 'Em': [52, 55, 59, 64], 'C': [48, 55, 60, 64], 'D': [50, 57, 62, 66]}
ROOT = {'G': 31, 'Em': 28, 'C': 36, 'D': 38}
LOOP = ['Em', 'C', 'G', 'D']
MEL = {'Em': [(0, 71), (2, 67)], 'C': [(0, 72), (2, 67)], 'G': [(0, 74), (2, 71)], 'D': [(0, 69), (2, 66)]}
gtr, mar, bass, kit = [], [], [], []
R = lambda x: round(x, 4)
for n in range(NB):
    ch = LOOP[n % 4]; t0 = n * BAR
    for b in range(4):
        t = t0 + b * B
        for j, k in enumerate(CH[ch] if b % 2 == 0 else CH[ch][1:]): gtr.append([R(t + 0.012 * j), k, B * 0.95, 56 if b == 0 else 44])
        bass.append([R(t), ROOT[ch] + (7 if b == 2 else 0), B * 0.85, 76 if b == 0 else 62])
        kit.append([R(t), 36 if b % 2 == 0 else 38, 0.2, 64 if b % 2 == 0 else 46])
        kit.append([R(t), 42, 0.1, 38]); kit.append([R(t + B / 2), 42, 0.1, 28])
    for b, k in MEL[ch]: mar.append([R(t0 + b * B), k, B * 1.5, 46])
END = NB * BAR
for j, k in enumerate(CH['G']): gtr.append([R(END + 0.02 * j), k, 2.4, 64])
bass.append([R(END), 31, 1.8, 80]); kit.append([R(END), 36, 0.2, 72]); mar.append([R(END), 74, 1.6, 50])
spec = {'bpm': BPM, 'dur': DUR, 'tracks': [
    {'name': 'jazz guitar', 'program': 26, 'sec': True, 'gain': 0.85, 'notes': gtr},
    {'name': 'clarinet', 'program': 71, 'sec': True, 'gain': 0.5, 'notes': mar},
    {'name': 'acoustic bass', 'program': 32, 'sec': True, 'gain': 0.7, 'notes': bass},
    {'name': 'brush kit', 'drums': True, 'program': 40, 'sec': True, 'gain': 0.7, 'notes': kit}]}
json.dump(spec, open('music.json', 'w')); print(BPM, NB, {t['name']: len(t['notes']) for t in spec['tracks']})
