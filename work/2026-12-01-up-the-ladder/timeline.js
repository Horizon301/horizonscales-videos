// timeline.js — "Up the ladder" (painters, F3 mid-action) with Kai's voice. Made by make_timeline.py from the voice lengths.
export const T = {"q": 0, "v0a": 1.74, "v0b": 3.04, "w1": 4.19, "w1b": 5.33, "w2": 6.86, "w2b": 8.02, "c1": 9.4, "c1b": 10.42, "bridge": 12.16, "fix1": 14.01, "fix1b": 15.49, "fix2": 16.29, "fix2b": 17.07, "fix2c": 17.73, "pay": 19.15, "pay2": 20.45, "end": 23.226, "shut": 23.78, "logo": 23.43, "tag1": 23.78, "tag2": 24.13, "serv": 24.53, "url": 24.88};
export const CUE = [T.bridge];
export const DUR = 26.13;
export const BPM = 93;
export const VO = [[0.2, "v0"], [4.19, "w1"], [6.86, "w2"], [9.4, "c1"], [12.16, "b"], [14.01, "f1"], [16.29, "f2"], [19.15, "v5"]];
export const CAPS = [
  [0.00, 1.74, "Your phone's/[buzzing.]"],
  [1.74, 3.04, "You're up/[the ladder.]"],
  [3.04, 4.19, "Will she/[wait?]"],
  [4.19, 5.33, "It's a/[homeowner.]"],
  [5.33, 6.86, "She wants/[a room painted.]"],
  [6.86, 8.02, "Your roller's/[wet.]"],
  [8.02, 9.40, "You let it/[ring.]"],
  [9.40, 10.42, "[No message.]"],
  [10.42, 12.16, "She calls/[the next painter.]"],
  [12.16, 14.01, "Here's/[the fix:]"],
  [14.01, 16.29, "Save a/[quick reply.]"],
  [16.29, 17.73, "When it rings,/[send it.]"],
  [17.73, 19.15, "[No typing.]"],
  [19.15, 20.45, "[Text back]/from the ladder."],
  [20.45, 23.33, "Next time,/[she waits.]"],
];
export const RINGS = [[4.49, 6.19], [10.72, 12.01]];
export const BUZZ = [[0.0, 3.99], [6.96, 8.27], [16.44, 17.02]];
export const CUTS = [T.w1, T.w2, T.c1, T.bridge, T.fix1, T.fix2];
export const HITS = CAPS.map(c => c[0]).filter(t => t > 0);
