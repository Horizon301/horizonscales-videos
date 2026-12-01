# #35 up-the-ladder · Dec 1, 2026 (nightly run)

- **Topic:** T1 (missed call while on a job; first T1 video in the v3 standard) · **Frame:** F3 (mid-action → what's happening → what it costs → the fix) · **VOICE (kai)** (Chatterbox from Kai's private clip; AI-content labels on) · **Trade:** painters (first painter video in the v3 standard)
- **Length:** 26.1 s (end card from 23.2 s) · 1080×1920, 30 fps · −14.2 LUFS, true peak −1.4 dBTP
- Built from the v3 standard (`kit/examples/model-3reasons/`, by way of #31's F3 build): big cartoon people, two-line captions with one yellow phrase, every line true, an ending that answers the opening question. No 1-2-3 chips because F3 has no list.

## Hook (hookscore.py)
- **"Painters: you're mid-job. Will she wait for your call?" · 47.0** ← picked (clearest, 9 words, fits two lines on the panel, and the ending answers it)
- "Painters: you're on the ladder. Will she wait?" · 47.0 (first line too long for the panel at a readable size)
- "Painters: your phone's buzzing mid-job. Will she wait?" · 47.0
- "Painters: your phone rings on the ladder. Now what?" · 47.0 (no question the ending can answer)
- "Painters: wet roller, ringing phone. Who gets the job?" · 39.2 (an ending that answers it would promise a job)

## Script (Kai's voice, every line checked by speech-to-text, 0 word errors, no re-runs)
| key | line | caption |
|---|---|---|
| v0 | Your phone is buzzing, and you're up on the ladder. Will she wait? | Your phone's / **buzzing.** → You're up / **the ladder.** → Will she / **wait?** |
| w1 | It's a homeowner. She wants a room painted. | It's a / **homeowner.** → She wants / **a room painted.** |
| w2 | Your roller's wet, so you let it ring. | Your roller's / **wet.** → You let it / **ring.** |
| c1 | No message. She calls the next painter. | **No message.** → She calls / **the next painter.** |
| b | So, here's the fix. (0.7 s pause before, recap card + mint flash) | Here's / **the fix:** |
| f1 | Save a quick reply on your phone. | Save a / **quick reply.** |
| f2 | When it rings, send it. No typing. | When it rings, / **send it.** → **No typing.** |
| v5 | Text back from the ladder, and next time, she waits for your call. (0.8 s pause, warm wash) | **Text back** / from the ladder. → Next time, / **she waits.** |

Truth check: no tease, no stats, prices, names or promises of jobs. The fix is a feature phones already have: iPhone calls it "Respond with Text" and Android calls it "Quick responses"; both let you save your own message and send it to a caller from the incoming-call screen without typing (checked Dec 1: https://www.makeuseof.com/tag/canned-text-responses-phone-calls/). The script says "no typing", not "one tap", because it takes two taps. The story is one homeowner; nothing is claimed about "most people". The ending answers the opening question ("Will she wait for your call?" → "…next time, she waits for your call.").

## Picture
A room being painted (lilac wall, the left part already rolled sage green with a wet edge and slow drips, blue tape along the white ceiling), the painter (white cap, painter's whites with paint spots, grey stubble) up a yellow step ladder with a wet roller in his raised hand; from frame 0 the phone in his chest pocket glows and shakes, and a big phone beside him shows "INCOMING CALL · Unknown number", shaking → the camera dips to the ladder and the pocket → a "Hands full!" bubble → her living room (mustard wall with three taped paint swatches, a window, a navy couch, a steaming coral mug): the homeowner (silver bun, emerald top) with her phone at her ear, "CALLING · Painter", then a "New color!" bubble → him rolling paint while the phone keeps ringing, then a close "MISSED CALL · 1 · Unknown number · No voicemail" → her phone "CALL ENDED · Painter" with a red "No message" stamp, then "CALLING · Next painter" → recap card "Why she left: Hands were full / You let it ring / No message left" (red ✕) → on a break by his white van (ladder on the roof rack) he types into "QUICK REPLY · Saved message": "On a job. I'll call you at noon.", green "Saved" → back up the ladder: INCOMING CALL with a "Message" button, a tap, then "To: Caller" with the green bubble "On a job. I'll call you at noon." and a "Sent" tag → her again, smiling, the text from "Painter" on her phone and an "I'll wait." bubble → plum end card.

## Sound
Band: 93 BPM 4-bar loop B♭–Gm–E♭–F, one chord per bar, plucked (pizzicato) strings + glockenspiel + acoustic bass + brush kit (sampled), nothing timed to cuts, last B♭ chord on the end card; band bus 0.28 under the voice. SFX (bus 0.12): his phone buzzing (three times, only while the picture shows it ringing) and the ringback she hears on her two calls.

## Checks
build.sh "All technical checks passed." · contact sheets (20 stills on the draft, 20 on the final: a person with a face in frame 0 and the phone shaking from the first frame, hook 2 lines / 9 words, captions match the voice, all words readable and spelled right) · zone overlay on 10 frames (no text in the avoid strips) · voice report: FAILED none · caption times inside each line set from speech-to-text word times · earshot critique ran (full pass): 0 critical, 0 major; minor notes only (near-mono mix, light low end, the last chord quieter than the body, left as is because the runbook allows one last chord and no sting). Its tips to add whooshes or hits on cuts were not followed because the runbook forbids sounds on cuts.
