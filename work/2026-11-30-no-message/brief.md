# #34 no-message · Nov 30, 2026 (nightly run)

- **Topic:** T2 (calls after hours and on weekends) · **Frame:** F2 (myth → the truth) · **VOICE (kai)** (Chatterbox from Kai's private clip; AI-content labels on) · **Trade:** plumbers (first plumber video in the v3 standard)
- **Length:** 31.3 s (end card from 28.4 s) · 1080×1920, 30 fps · −14.1 LUFS, true peak −1.4 dBTP
- Built from the v3 standard (`kit/examples/model-3reasons/`, by way of #30's F2 build): big cartoon people, two-line captions with one yellow phrase, every line true, an ending that answers the opening question. No 1-2-3 chips because F2 has no list.

## Hook (hookscore.py)
- **"Plumbers: she called at 9 PM. Why no message?" · 59.0** ← picked (clearest and highest; 2 lines, 9 words)
- "Plumbers: she called at 9 PM. Why didn't she leave a message?" · 57.6 (12 words, too long for the panel)
- "Plumbers: her pipe leaked at 9 PM. Who answered?" · 47.0
- "Plumbers: do night callers really leave a message?" · 30.0

## Script (Kai's voice, every line checked by speech-to-text, 0 word errors)
| key | line | caption |
|---|---|---|
| v0 | She called you at nine at night. Why didn't she leave a message? | She called you / **at 9 at night.** → Why didn't she / **leave a message?** |
| m (the myth) | You figure, if it matters, they'll leave a message. | You figure, / **if it matters,** → they'll leave / **a message.** |
| s1 | Her pipe is leaking. She calls you. It rings and rings. | Her pipe / **is leaking.** → She **calls you.** → It rings / **and rings.** |
| s3 | She hangs up, and calls the next plumber. | She **hangs up.** → She calls / **the next plumber.** |
| b | So, here's the truth. (0.7 s pause before, recap card + mint flash) | Here's / **the truth:** |
| t | She needs help tonight, not tomorrow. | She needs help / **tonight.** → **Not** tomorrow. |
| f1 | Forward your night calls to someone who can pick up. | Forward your / **night calls** → to someone who / **can pick up.** |
| f2 | Or text back right away, and say when you'll call. | Or text back / **right away.** → Say when / **you'll call.** |
| v5 | Answer at night, and next time, she talks to you. (0.8 s pause, warm wash) | **Answer** at night. → Next time, she / **talks to you.** |

Truth check: no tease, no stats, prices, names or promises. The story is one homeowner; nothing is claimed about "most people". The ending answers the opening question ("Why didn't she leave a message?" → she needed help tonight; "Answer at night, and next time, she talks to you."). The ending is in the owner's hands (he answers), not a promise that she books. Services only on the end card.

Voice notes: two lines were made a second time. v0: the checker flagged it only because speech-to-text wrote "9" where the script said "nine"; re-run once with "9" in the script, 0 errors on all 3 takes. t: the first wording ("not a callback tomorrow") passed the checker, but a second speech-to-text pass heard "now to call back", so it was rewritten more plainly ("not tomorrow") and re-run once: 0 errors on all 3 takes and on two speech-to-text models.

## Picture
Her kitchen at night (indigo wall, a window with a crescent moon and stars, a coral pendant lamp, teal cabinets), a pipe under the sink spraying water from frame 0 and a puddle on the floor; the homeowner (blonde bun, lilac robe with a cream collar), worried, her phone "CALL ENDED · Plumber · 9:02 PM · No message", a "No time!" thought bubble → the plumber (red cap, blue work shirt, PLUMBING tag) at home on a teal couch with a mug, lamp on, his phone "AFTER HOURS · voicemail · Leave a message…", then a yellow "They'll leave one" → her again: she looks at the leak, calls, phone at her ear, "CALLING · Plumber · Ring 3… 4… 5…" → "VOICEMAIL" with a red "HUNG UP" stamp, then "CALLING · Next plumber" → recap card "Why no message: It rang and rang / Got voicemail / Leak can't wait" (red ✕) → her phone "SHE NEEDS HELP · Tonight", "Tomorrow" struck out in red → his phone "NIGHT CALLS · After hours ↓ Forward to on-call phone ✓" → "TEXT BACK: Missed your call. Calling you in 10 min. ✓ Sent · 9:03 PM" → her, smiling, "ON THE LINE · Plumber · Answered" and a "Got one!" thought bubble → plum end card.

## Sound
Band: 93 BPM 4-bar loop Em–C–G–D, one chord per bar, jazz guitar + clarinet + acoustic bass + brush kit (sampled), nothing timed to cuts, last G chord on the end card; band bus 0.28 under the voice. SFX: only the ringback she hears on her two calls (bus 0.12).

## Checks
build.sh "All technical checks passed." · contact sheets (24 stills on the draft, 22 on the final: a person with a face in frame 0 and water spraying from the first frame, hook 2 lines / 9 words, captions match the voice, all words readable) · zone overlay on 8 frames (no text in the avoid strips) · voice report: FAILED none · caption times inside each line set from speech-to-text word times · earshot critique ran: 0 critical; 1 major (the last chord on the end card is quieter than the body; left as is, as on Nov 28–29, because the runbook allows one last chord and no sting); minor notes only (near-mono mix, light low end).
