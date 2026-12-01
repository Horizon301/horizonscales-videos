"""Lays the voice out like the model: gaps 0.35-0.45 s, 0.7 s before the turn, 0.8 s before the ending. Caption and scene
times inside a line come from speech-to-text word times (audio/vo/words.json, made by word_times.py). The music tempo
(92-108 BPM) is picked so the end card starts on a whole bar as soon as possible after the last word. Writes timeline.js."""
import json, math, os
R = json.load(open('audio/vo/report.json')); d = lambda k: R[k]['dur']
WT = json.load(open('audio/vo/words.json')) if os.path.exists('audio/vo/words.json') else {}
t = 0.2; at = {}
order = [('v0', 0.0), ('w1', 0.4), ('w2', 0.4), ('c1', 0.5), ('b', 0.7), ('f1', 0.35), ('f2', 0.55), ('v5', 0.8)]
for k, gap in order:
    if k != 'v0': t += gap
    at[k] = round(t, 2); t += d(k)
v5end = t
best = None
for bpm in range(92, 109):
    bar = 240 / bpm; end = math.ceil((v5end + 0.25) / bar) * bar
    if best is None or end < best[1] - 1e-6: best = (bpm, end, bar)
BPM, end, BAR = best; end = round(end, 3)
def word(k, w, f):
    """start of word w in line k (minus a small lead), else the fraction f of the line"""
    for ww, s in WT.get(k, []):
        if ww == w: return round(at[k] + max(0, s - 0.06), 2)
    return round(at[k] + d(k) * f, 2)
T = {'q': 0, 'v0a': word('v0', "you're", 0.45), 'v0b': word('v0', 'will', 0.74), 'w1': at['w1'], 'w1b': word('w1', 'she', 0.4), 'w2': at['w2'], 'w2b': word('w2', 'so', 0.5),
     'c1': at['c1'], 'c1b': word('c1', 'she', 0.36), 'bridge': at['b'], 'fix1': at['f1'], 'fix1b': round(at['f1'] + d('f1') - 0.25, 2), 'fix2': at['f2'],
     'fix2b': word('f2', 'send', 0.42), 'fix2c': word('f2', 'no', 0.68), 'pay': at['v5'], 'pay2': word('v5', 'and', 0.45),
     'end': end, 'shut': round(end + 0.55, 2), 'logo': round(end + 0.2, 2), 'tag1': round(end + 0.55, 2), 'tag2': round(end + 0.9, 2), 'serv': round(end + 1.3, 2), 'url': round(end + 1.65, 2)}
DUR = round(end + 2.9, 2); NB = int(round(end / BAR))
caps = [(0, T['v0a'], "Your phone's/[buzzing.]"), (T['v0a'], T['v0b'], "You're up/[the ladder.]"), (T['v0b'], T['w1'], "Will she/[wait?]"),
        (T['w1'], T['w1b'], "It's a/[homeowner.]"), (T['w1b'], T['w2'], "She wants/[a room painted.]"),
        (T['w2'], T['w2b'], "Your roller's/[wet.]"), (T['w2b'], T['c1'], "You let it/[ring.]"),
        (T['c1'], T['c1b'], "[No message.]"), (T['c1b'], T['bridge'], "She calls/[the next painter.]"),
        (T['bridge'], T['fix1'], "Here's/[the fix:]"),
        (T['fix1'], T['fix2'], "Save a/[quick reply.]"),
        (T['fix2'], T['fix2c'], "When it rings,/[send it.]"), (T['fix2c'], T['pay'], "[No typing.]"),
        (T['pay'], T['pay2'], "[Text back]/from the ladder."), (T['pay2'], round(end + 0.1, 2), "Next time,/[she waits.]")]
rings = [[round(T['w1'] + 0.3, 2), round(min(T['w1'] + 2.0, T['w2'] - 0.2), 2)], [round(T['c1b'] + 0.3, 2), round(T['bridge'] - 0.15, 2)]]
buzz = [[0.0, round(T['w1'] - 0.2, 2)], [round(T['w2'] + 0.1, 2), round(T['w2b'] + 0.25, 2)], [round(T['fix2'] + 0.15, 2), round(T['fix2b'] - 0.05, 2)]]
js = ["// timeline.js — \"Up the ladder\" (painters, F3 mid-action) with Kai's voice. Made by make_timeline.py from the voice lengths.",
      "export const T = " + json.dumps(T) + ";", "export const CUE = [T.bridge];", f"export const DUR = {DUR};", f"export const BPM = {BPM};",
      "export const VO = " + json.dumps([[at[k], k] for k, _ in order]) + ";", "export const CAPS = ["]
js += [f"  [{a:.2f}, {b:.2f}, {json.dumps(c)}]," for a, b, c in caps] + ["];",
      "export const RINGS = " + json.dumps(rings) + ";", "export const BUZZ = " + json.dumps(buzz) + ";",
      "export const CUTS = [T.w1, T.w2, T.c1, T.bridge, T.fix1, T.fix2];", "export const HITS = CAPS.map(c => c[0]).filter(t => t > 0);"]
open('timeline.js', 'w').write("\n".join(js) + "\n"); print(T, 'DUR', DUR, 'BPM', BPM, 'NB', NB, 'v5end', round(v5end, 2))
json.dump({'DUR': DUR, 'NB': NB, 'BPM': BPM}, open('audio/len.json', 'w'))
