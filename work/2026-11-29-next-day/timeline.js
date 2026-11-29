// timeline.js — "Next day" (house cleaners, F1 question -> 3 problems -> 3 fixes) with Kai's voice. Made by make_timeline.py from the voice lengths.
export const T = {"q": 0, "q_b": 2.12, "list": 3.39, "list_b": 4.39, "list_c": 5.19, "one": 7.24, "one_b": 9.44, "two": 10.49, "two_b": 11.63, "three": 12.63, "three_b": 14.25, "bridge": 15.56, "fix1": 18.3, "fix2": 20.71, "fix3": 22.01, "pay": 24.86, "pay2": 25.9, "end": 27.789, "shut": 28.34, "logo": 27.99, "tag1": 28.34, "tag2": 28.69, "serv": 29.09, "url": 29.44};
export const CUE = [T.bridge];
export const DUR = 30.69;
export const BPM = 95;
export const VO = [[0.2, "v0"], [3.39, "v1"], [7.24, "p1"], [10.49, "p2"], [12.63, "p3"], [15.56, "b"], [18.3, "f1"], [20.71, "f2"], [22.01, "f3"], [24.86, "v5"]];
export const CAPS = [
  [0.00, 2.12, "She asked/[two cleaners.]"],
  [2.12, 3.39, "Who/[replied first?]"],
  [3.39, 4.39, "[Not you.]"],
  [4.39, 5.19, "[Three]/reasons."],
  [5.19, 7.24, "#1 happens/[before you see it.]"],
  [7.24, 10.49, "An inbox/[you never open.]"],
  [10.49, 12.63, "You answered/[the next day.]"],
  [12.63, 15.56, "Your reply:/[“Call us.”]"],
  [15.56, 18.30, "How to fix/[all three:]"],
  [18.30, 20.71, "Send requests/[to your phone.]"],
  [20.71, 22.01, "Reply/[right away.]"],
  [22.01, 24.86, "Offer a day/[and a time.]"],
  [24.86, 25.90, "Fix/[all three.]"],
  [25.90, 27.89, "Next time,/[you reply first.]"],
];
export const BUZZ = [[18.65, 20.05]];
export const CUTS = [T.list, T.one, T.two, T.three, T.bridge, T.fix1, T.fix2, T.fix3];
export const HITS = CAPS.map(c => c[0]).filter(t => t > 0);
