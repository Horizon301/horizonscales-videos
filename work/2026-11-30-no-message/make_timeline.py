"""Lays the voice out like the model: gaps 0.3-0.45 s, 0.7 s before the turn, 0.8 s before the ending. Caption and scene
times inside a line come from speech-to-text word times (audio/vo/words.json, made by word_times.py). The music tempo
(92-108 BPM) is picked so the end card starts on a whole bar as soon as possible after the last word. Writes timeline.js."""
import json, math, os
R = json.load(open('audio/vo/report.json')); d = lambda k: R[k]['dur']
WT = json.load(open('audio/vo/words.json')) if os.path.exists('audio/vo/words.json') else {}
t = 0.2; at = {}
order = [('v0', 0.0), ('m', 0.35), ('s1', 0.45), ('s3', 0.35), ('b', 0.7), ('t', 0.3), ('f1', 0.45), ('f2', 0.3), ('v5', 0.8)]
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
T = {'q': 0, 'q_b': word('v0', 'why', 0.5), 'm': at['m'], 'm2': word('m', "they'll", 0.58), 's1': at['s1'], 's1a': word('s1', 'she', 0.36), 's1b': word('s1', 'it', 0.62),
     's3': at['s3'], 's3b': word('s3', 'and', 0.4), 'bridge': at['b'], 'truth': at['t'], 't_b': word('t', 'not', 0.5), 'fix1': at['f1'], 'f1_b': word('f1', 'to', 0.45),
     'fix2': at['f2'], 'f2_b': word('f2', 'and', 0.5), 'pay': at['v5'], 'pay2': word('v5', 'and', 0.36),
     'end': end, 'shut': round(end + 0.55, 2), 'logo': round(end + 0.2, 2), 'tag1': round(end + 0.55, 2), 'tag2': round(end + 0.9, 2), 'serv': round(end + 1.3, 2), 'url': round(end + 1.65, 2)}
DUR = round(end + 2.9, 2); NB = int(round(end / BAR))
caps = [(0, T['q_b'], "She called you/[at 9 at night.]"), (T['q_b'], T['m'], "Why didn't she/[leave a message?]"),
        (T['m'], T['m2'], "You figure,/[if it matters,]"), (T['m2'], T['s1'], "they'll leave/[a message.]"),
        (T['s1'], T['s1a'], "Her pipe/[is leaking.]"), (T['s1a'], T['s1b'], "She [calls you.]"), (T['s1b'], T['s3'], "It rings/[and rings.]"),
        (T['s3'], T['s3b'], "She [hangs up.]"), (T['s3b'], T['bridge'], "She calls/[the next plumber.]"),
        (T['bridge'], T['truth'], "Here's/[the truth:]"), (T['truth'], T['t_b'], "She needs help/[tonight.]"), (T['t_b'], T['fix1'], "[Not] tomorrow."),
        (T['fix1'], T['f1_b'], "Forward your/[night calls]"), (T['f1_b'], T['fix2'], "to someone who/[can pick up.]"),
        (T['fix2'], T['f2_b'], "Or text back/[right away.]"), (T['f2_b'], T['pay'], "Say when/[you'll call.]"),
        (T['pay'], T['pay2'], "[Answer] at night."), (T['pay2'], round(end + 0.1, 2), "Next time, she/[talks to you.]")]
js = ["// timeline.js — \"No message\" (plumbers, F2 myth -> truth) with Kai's voice. Made by make_timeline.py from the voice lengths.",
      "export const T = " + json.dumps(T) + ";", "export const CUE = [T.bridge];", f"export const DUR = {DUR};", f"export const BPM = {BPM};",
      "export const VO = " + json.dumps([[at[k], k] for k, _ in order]) + ";", "export const CAPS = ["]
js += [f"  [{a:.2f}, {b:.2f}, {json.dumps(c, ensure_ascii=False)}]," for a, b, c in caps] + ["];",
      f"export const RINGS = [[{T['s1a'] + 0.35:.2f}, {T['s3'] - 0.05:.2f}], [{T['s3b'] + 0.3:.2f}, {T['bridge'] - 0.15:.2f}]];", "export const BUZZ = [];",
      "export const CUTS = [T.m, T.s1, T.s3, T.bridge, T.truth, T.fix1, T.fix2];", "export const HITS = CAPS.map(c => c[0]).filter(t => t > 0);"]
open('timeline.js', 'w').write("\n".join(js) + "\n"); print(T, 'DUR', DUR, 'BPM', BPM, 'NB', NB, 'v5end', round(v5end, 2))
json.dump({'DUR': DUR, 'NB': NB, 'BPM': BPM}, open('audio/len.json', 'w'))
