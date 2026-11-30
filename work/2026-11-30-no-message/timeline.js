// timeline.js — "No message" (plumbers, F2 myth -> truth) with Kai's voice. Made by make_timeline.py from the voice lengths.
export const T = {"q": 0, "q_b": 2.62, "m": 4.3, "m2": 6.34, "s1": 7.64, "s1a": 8.96, "s1b": 9.8, "s3": 11.17, "s3b": 11.95, "bridge": 14.21, "truth": 16.01, "t_b": 17.21, "fix1": 18.25, "f1_b": 19.35, "fix2": 21.23, "f2_b": 22.69, "pay": 25.21, "pay2": 26.09, "end": 28.387, "shut": 28.94, "logo": 28.59, "tag1": 28.94, "tag2": 29.29, "serv": 29.69, "url": 30.04};
export const CUE = [T.bridge];
export const DUR = 31.29;
export const BPM = 93;
export const VO = [[0.2, "v0"], [4.3, "m"], [7.64, "s1"], [11.17, "s3"], [14.21, "b"], [16.01, "t"], [18.25, "f1"], [21.23, "f2"], [25.21, "v5"]];
export const CAPS = [
  [0.00, 2.62, "She called you/[at 9 at night.]"],
  [2.62, 4.30, "Why didn't she/[leave a message?]"],
  [4.30, 6.34, "You figure,/[if it matters,]"],
  [6.34, 7.64, "they'll leave/[a message.]"],
  [7.64, 8.96, "Her pipe/[is leaking.]"],
  [8.96, 9.80, "She [calls you.]"],
  [9.80, 11.17, "It rings/[and rings.]"],
  [11.17, 11.95, "She [hangs up.]"],
  [11.95, 14.21, "She calls/[the next plumber.]"],
  [14.21, 16.01, "Here's/[the truth:]"],
  [16.01, 17.21, "She needs help/[tonight.]"],
  [17.21, 18.25, "[Not] tomorrow."],
  [18.25, 19.35, "Forward your/[night calls]"],
  [19.35, 21.23, "to someone who/[can pick up.]"],
  [21.23, 22.69, "Or text back/[right away.]"],
  [22.69, 25.21, "Say when/[you'll call.]"],
  [25.21, 26.09, "[Answer] at night."],
  [26.09, 28.49, "Next time, she/[talks to you.]"],
];
export const RINGS = [[9.31, 11.12], [12.25, 14.06]];
export const BUZZ = [];
export const CUTS = [T.m, T.s1, T.s3, T.bridge, T.truth, T.fix1, T.fix2];
export const HITS = CAPS.map(c => c[0]).filter(t => t > 0);
