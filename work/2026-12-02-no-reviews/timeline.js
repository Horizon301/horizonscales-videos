// timeline.js — "No reviews" (appliance repair, F4 if-you-are-a) with Kai's voice. Made by make_timeline.py from the voice lengths.
export const T = {"q": 0, "q2": 2.76, "p1": 3.77, "p1b": 4.67, "p2": 7.07, "p2b": 8.15, "p2c": 9.21, "c1": 10.41, "c1b": 11.29, "bridge": 12.96, "fix1": 14.81, "fix1a": 16.05, "fix2": 17.27, "f2a": 17.93, "f2b": 18.13, "pay": 20.34, "pay2": 21.7, "pay3": 23.22, "end": 24.444, "shut": 24.99, "logo": 24.64, "tag1": 24.99, "tag2": 25.34, "serv": 25.74, "url": 26.09};
export const CUE = [T.bridge];
export const DUR = 27.34;
export const BPM = 108;
export const VO = [[0.2, "v0"], [3.77, "p1"], [7.07, "p2"], [10.41, "c1"], [12.96, "b"], [14.81, "f1"], [17.27, "f2"], [20.34, "v5"]];
export const CAPS = [
  [0.00, 2.76, "Fix appliances?/[No reviews?]"],
  [2.76, 3.77, "[Watch this.]"],
  [3.77, 4.67, "Her washer's/[leaking.]"],
  [4.67, 7.07, "She looks up/[appliance repair.]"],
  [7.07, 8.15, "[Two names]/come up."],
  [8.15, 9.21, "One has/[reviews.]"],
  [9.21, 10.41, "Yours has/[none.]"],
  [10.41, 12.96, "She calls the one/[with reviews.]"],
  [12.96, 14.81, "Here's/[the fix:]"],
  [14.81, 17.27, "Every job:/[ask for a review.]"],
  [17.27, 18.13, "[Text them]/the link."],
  [18.13, 20.34, "So it's/[easy to do.]"],
  [20.34, 21.70, "Ask after/[every job.]"],
  [21.70, 24.54, "Next time,/[you have reviews.]"],
];
export const RINGS = [[11.64, 12.81]];
export const BUZZ = [];
export const CUTS = [T.p1, T.p2, T.c1, T.bridge, T.fix1, T.fix2];
export const HITS = CAPS.map(c => c[0]).filter(t => t > 0);
