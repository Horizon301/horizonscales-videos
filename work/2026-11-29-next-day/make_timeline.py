"""Lays the voice out like the model: gaps 0.3-0.4 s, 0.7 s before the turn, 0.8 s before the ending. Caption and scene
times inside a line come from speech-to-text word times (audio/vo/words.json, made by word_times.py). The music tempo
(92-108 BPM) is picked so the end card starts on a whole bar as soon as possible after the last word. Writes timeline.js."""
import json, math, os
R = json.load(open('audio/vo/report.json')); d = lambda k: R[k]['dur']
WT = json.load(open('audio/vo/words.json')) if os.path.exists('audio/vo/words.json') else {}
t = 0.2; at = {}
order = [('v0', 0.0), ('v1', 0.3), ('p1', 0.4), ('p2', 0.35), ('p3', 0.35), ('b', 0.7), ('f1', 0.4), ('f2', 0.35), ('f3', 0.35), ('v5', 0.8)]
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
T = {'q': 0, 'q_b': word('v0', 'who', 0.62), 'list': at['v1'], 'list_b': word('v1', 'three', 0.2), 'list_c': word('v1', 'and', 0.42),
     'one': at['p1'], 'one_b': word('p1', 'never', 0.72), 'two': at['p2'], 'two_b': word('p2', 'next', 0.62), 'three': at['p3'], 'three_b': word('p3', 'call', 0.7),
     'bridge': at['b'], 'fix1': at['f1'], 'fix2': at['f2'], 'fix3': at['f3'], 'pay': at['v5'], 'pay2': word('v5', 'and', 0.36),
     'end': end, 'shut': round(end + 0.55, 2), 'logo': round(end + 0.2, 2), 'tag1': round(end + 0.55, 2), 'tag2': round(end + 0.9, 2), 'serv': round(end + 1.3, 2), 'url': round(end + 1.65, 2)}
DUR = round(end + 2.9, 2); NB = int(round(end / BAR))
caps = [(0, T['q_b'], "She asked/[two cleaners.]"), (T['q_b'], T['list'], "Who/[replied first?]"),
        (T['list'], T['list_b'], "[Not you.]"), (T['list_b'], T['list_c'], "[Three]/reasons."), (T['list_c'], T['one'], "#1 happens/[before you see it.]"),
        (T['one'], T['two'], "An inbox/[you never open.]"), (T['two'], T['three'], "You answered/[the next day.]"), (T['three'], T['bridge'], "Your reply:/[“Call us.”]"),
        (T['bridge'], T['fix1'], "How to fix/[all three:]"), (T['fix1'], T['fix2'], "Send requests/[to your phone.]"), (T['fix2'], T['fix3'], "Reply/[right away.]"),
        (T['fix3'], T['pay'], "Offer a day/[and a time.]"), (T['pay'], T['pay2'], "Fix/[all three.]"), (T['pay2'], round(end + 0.1, 2), "Next time,/[you reply first.]")]
js = ["// timeline.js — \"Next day\" (house cleaners, F1 question -> 3 problems -> 3 fixes) with Kai's voice. Made by make_timeline.py from the voice lengths.",
      "export const T = " + json.dumps(T) + ";", "export const CUE = [T.bridge];", f"export const DUR = {DUR};", f"export const BPM = {BPM};",
      "export const VO = " + json.dumps([[at[k], k] for k, _ in order]) + ";", "export const CAPS = ["]
js += [f"  [{a:.2f}, {b:.2f}, {json.dumps(c, ensure_ascii=False)}]," for a, b, c in caps] + ["];",
      f"export const BUZZ = [[{T['fix1'] + 0.35:.2f}, {min(T['fix1'] + 1.75, T['fix2'] - 0.1):.2f}]];",
      "export const CUTS = [T.list, T.one, T.two, T.three, T.bridge, T.fix1, T.fix2, T.fix3];", "export const HITS = CAPS.map(c => c[0]).filter(t => t > 0);"]
open('timeline.js', 'w').write("\n".join(js) + "\n"); print(T, 'DUR', DUR, 'BPM', BPM, 'NB', NB, 'v5end', round(v5end, 2))
json.dump({'DUR': DUR, 'NB': NB, 'BPM': BPM}, open('audio/len.json', 'w'))
