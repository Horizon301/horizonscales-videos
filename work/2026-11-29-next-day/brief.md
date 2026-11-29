# #33 next-day · Nov 29, 2026 (nightly run)

- **Topic:** T4 (slow reply to a text or website form) · **Frame:** F1 (question → 3 problems → 3 fixes) · **VOICE (kai)** (Chatterbox from Kai's private clip; AI-content labels on) · **Trade:** house cleaners (first cleaner video)
- **Length:** 30.7 s (end card from 27.8 s) · 1080×1920, 30 fps · −14.2 LUFS, true peak −1.4 dBTP
- Built from the v3 standard (`kit/examples/model-3reasons/`): big cartoon people, two-line captions with one yellow phrase, 1 2 3 chips, all problems first, one turn line with a recap card, then all fixes, an ending that answers the hook's question.

## Hook (hookscore.py)
- **"Cleaners: she asked for a quote. Who replied first?" · 52.4** ← picked (clearest and highest: names the trade, the moment and the question in nine words; the ending answers it)
- "Cleaners: her quote request sat unread. Who got the job?" · 39.2 (gives away reason one)
- "House cleaners: she wanted a quote. Why'd she book someone else?" · 37.8 (eleven words, too long for two lines)
- "Cleaners: why did she book the other cleaner?" · 30.0 (no moment, nothing concrete)

## Script (Kai's voice, every line checked by speech-to-text, 0 word errors)
| key | line | caption |
|---|---|---|
| v0 | She asked two cleaners for a quote. Who replied first? | She asked / **two cleaners.** → Who / **replied first?** |
| v1 | Not you. Three reasons, and the first happens before you see it. | **Not you.** → **Three** / reasons. → #1 happens / **before you see it.** |
| p1 | One. Her request went to an inbox you never open. | An inbox / **you never open.** |
| p2 | Two. You answered the next day. | You answered / **the next day.** |
| p3 | Three. Your reply just said, call us. | Your reply: / **“Call us.”** |
| b | So, here's how to fix all three. (0.7 s pause before, recap card + mint flash) | How to fix / **all three:** |
| f1 | Send every request straight to your phone. | Send requests / **to your phone.** |
| f2 | Reply right away. | Reply / **right away.** |
| f3 | And offer a day and a time. | Offer a day / **and a time.** |
| v5 | Fix all three, and next time, you reply first. (0.8 s pause, warm wash) | Fix / **all three.** → Next time, / **you reply first.** |

Truth check: the tease is literally true (reason one, the request landing in an inbox nobody opens, happens before the owner sees the message). No stats, prices, names or promises. The ending says **you reply first**, which is in the owner's hands; it doesn't say she books. The fixes are plain advice. The ending answers the hook ("Who replied first?" → "next time, you reply first.").

## Picture
Her living room (peach striped wall, a FRIDAY · Guests! calendar, a window, a purple couch): the homeowner (dark bun, teal sweater) smiles at a big phone that says BOOKED · Other cleaner · Thursday 9 AM, sparkles around it from frame 0 → "Not you.": the cleaner (coral polka-dot bandana, periwinkle shirt, cream CLEANING apron, yellow rubber gloves) scrubbing in a mint-tiled bathroom with soap bubbles, her phone: REPLIES · Other cleaner 1st / You · No reply yet → reason 1: QUOTE INBOX, an envelope with a red 1, then a red "Never opened" → reason 2: a sunrise street of small houses, coffee in hand, MESSAGES: She asked Mon 6:10 PM / You replied Tue 9:40 AM (red) → reason 3: the homeowner frowning at "Your reply: Thanks! Call us." and a red "No day. No time." → the turn: recap card "Why you were second: Unopened inbox / Next-day reply / Just “Call us”" (red ✕) → fix 1: her phone buzzes in the bathroom, 2:15 PM, NEW · Quote request → fix 2: daytime street, She asked 6:10 PM / You replied 6:14 PM (green) → fix 3: the homeowner's phone: "I can come Wed at 9 or Thu at 1." → ending: REPLIES · Your business 1st / Other cleaner → plum end card.

## Sound
Band: 95 BPM 4-bar loop A–F♯m–D–E, one chord per bar, harp + flute + acoustic bass + jazz kit (kick and side stick), sampled, nothing timed to cuts, last A chord on the end card; band bus 0.28 under the voice. SFX: only the cleaner's phone buzzing when the request reaches it (bus 0.12).

## Checks
build.sh "All technical checks passed." · contact sheets (21 stills on the draft, then 23 on the final: a person with a face in frame 0, sparkles and her bounce moving from the first frame, hook 2 lines / 9 words, captions match the voice, all words readable) · zone overlay on 10 frames (no text in the avoid strips) · voice report: FAILED none · caption times inside each line set from speech-to-text word times · earshot critique ran: 0 critical; 1 major (the last chord on the end card is quieter than the body; left as is, as on Nov 28, because the runbook allows one last chord and no sting).
