# #36 no-reviews · Dec 2, 2026 (nightly run)

- **Topic:** T6 (showing up, but someone else gets picked: no reviews; first T6 video in the v3 standard) · **Frame:** F4 ("If you're a ___, watch this" → the problem → the fix) · **VOICE (kai)** (Chatterbox from Kai's private clip; AI-content labels on) · **Trade:** appliance repair (first appliance repair video)
- **Length:** 27.3 s (end card from 24.4 s) · 1080×1920, 30 fps · −14.2 LUFS, true peak −1.2 dBTP
- Built from the v3 standard (`kit/examples/model-3reasons/`, by way of #32's F4 build): big cartoon people, two-line captions with one yellow phrase, every line true, an ending that answers the hook's question. No 1-2-3 chips because F4 has no list.
- Not a repeat of #27 three-reviews (T6, a "which one would you call?" game with three listings and no fix): tonight is a story with two listings and the fix is the new part.

## Hook (hookscore.py)
- **"Appliance repair: no reviews yet. Who does she call?" · 59.6** ← picked (clearest: names the trade, the problem and the question in eight words; the ending answers it)
- "Her washer's leaking. Why didn't she call you?" · 77.8 (not picked: doesn't name the trade, and the next line answers it)
- "Appliance repair: zero reviews. Will she call you?" · 58.4
- "Appliance repair: zero reviews. Who does she call?" · 50.6

## Script (Kai's voice, every line checked by speech-to-text, 0 word errors on the first run)
| key | line | caption |
|---|---|---|
| v0 | If you fix appliances and you have no reviews, watch this. | Fix appliances? / **No reviews?** → **Watch this.** |
| p1 | Her washer's leaking, so she looks up appliance repair. | Her washer's / **leaking.** → She looks up / **appliance repair.** |
| p2 | Two names come up. One has reviews. Yours has none. | **Two names** / come up. → One has / **reviews.** → Yours has / **none.** |
| c1 | So she calls the one with reviews. | She calls the one / **with reviews.** |
| b | So, here's the fix. (0.7 s pause before, recap card + mint flash) | Here's / **the fix:** |
| f1 | After every job, ask for a review. | Every job: / **ask for a review.** |
| f2 | Text them the link, so it's easy to do. | **Text them** / the link. → So it's / **easy to do.** |
| v5 | Ask after every job, and next time, you're the one with reviews. (0.8 s pause, warm wash) | Ask after / **every job.** → Next time, / **you have reviews.** |

Truth check: no tease, no stats, prices, real names or promises. The star rows and the "38 reviews" / "12 reviews" counts are made-up listings inside the story (as in #27), not claims. The ending says you're the one **with reviews**, not that she will call. "After every job" (every customer, not only the happy ones, and nothing offered in return) matches the review rules of the big map and search listings, which let a business share a link to ask for reviews but bar rewards and asking only happy customers. Checked Dec 2, 2026: https://support.google.com/business/thread/368691752/policy-violation-reports-for-fake-engagement-not-being-actioned?hl=en (quotes the policy and the "Share a link or QR code to request reviews" help text). No map app or company is named in the video.

## Picture
Her laundry room (sky-blue wall, white tiles, a shelf with towels and soap): the washer shakes and pours suds from frame 0, bubbles float up, the homeowner (dark curly hair, coral top with a cream collar) gasps, an "Oh no!" thought bubble, her thumb typing on a big phone → the search bar fills in "appliance repair" → close-up: two results, "Repair shop A · ★★★★★ · 38 reviews" lights up green, then "Your business · ☆☆☆☆☆ · No reviews yet" lights up red → her thumb taps the first, "CALLING · Repair shop A", phone at her ear → the repair owner (yellow cap, grey work shirt, REPAIR label) in a mint kitchen by a fridge with a green "Fixed" tag, the recap card "Why she picked them: Two names came up / One had reviews / Yours had none" (red ✕) → his phone "JOB DONE · Fridge fixed", a yellow "Ask for a review" button pops → his text "Thanks for having me out! Could you leave a review?" with a "Review link" chip, then "Sent" → her again, smiling: "Your business · ★★★★★ · 12 reviews" in green, a "This one!" bubble, then "CALLING · Your business" → plum end card.

## Sound
Band: 108 BPM 4-bar loop E–C♯m–A–B, one chord per bar, steel-string guitar + kalimba + acoustic bass + brush kit (sampled), nothing timed to cuts, last E chord on the end card; band bus 0.28 under the voice. SFX: only the ringback she hears when she calls the repair shop (bus 0.12).

## Checks
build.sh "All technical checks passed." · contact sheets (22 stills, then one every 2 s: a person with a face in frame 0, the washer shaking and bubbles moving from the first frame, hook 2 lines, captions match the voice, all words readable) · zone overlay on 10 frames (no text in the avoid strips) · voice report: FAILED none · caption times inside each line set from speech-to-text word times · earshot critique ran: 0 critical; 1 major (the last chord on the end card is quieter than the body; left as is because the runbook allows only one last chord and no sting), minor notes only otherwise.
