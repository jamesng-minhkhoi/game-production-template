# First finished level (gate GS)
Status: READY. This file is process, not a form to fill.

## Why this exists
In the first game made with this template, the art, effects, sound and shop were each left to improve later. The independent scores were 7.4 for art and 5.3 for effects against a bar of 8, and the sound score was marked BLOCKED because nobody could listen. Work went on to eight missions, 13 languages and two store listings anyway. The owner then rejected the menus, the store pictures, the sound, the effects and the environments one by one.

Advice did not prevent that, so this gate stops the work. Until it passes, make no second level, no further languages, no store pictures and no store upload.

## What must be in the one level
All of it is final quality, in the real engine, on a real phone:
- **Place:** ground or water, sky or light, weather, props and distant scenery, all with motion when nothing happens.
- **Main character or vehicle, one normal enemy, one tough enemy or boss.**
- **Combat impact:** every fight row of `spec/GAME_FEEL.md`, with its sound.
- **Sound:** home music, fight music, tension or boss music, win and loss pieces, background sound of the place, and every action and danger sound in the level. Real recordings or licensed music only (`spec/SOUND_MUSIC_BIBLE.md`, source rule).
- **HUD and result screen** in the look the owner chose, passing row UI5 (made by hand, same material as the world).
- **Shop in test mode:** one gold pack, one look that visibly changes the character or vehicle, one rewarded ad with a test ad. Each can be reached from the home or result screen, and each reward really arrives.

## Order
1. Build the level. Use placeholders only while building, and mark them `PLACEHOLDER` in the manifests.
2. Record one 60-second video with sound from the phone: home, a fight, the busiest moment, the win, the shop.
3. Get independent scores for VA1, VA4, FX2, UI2 and AU2 beside the same moments of three leading games. Below 8: fix and record again. A change of music or effects makes the old score invalid.
4. If the reviewer cannot hear, do not mark AU2 as BLOCKED and continue. Ask a person, or let the owner's answer in step 5 be the sound score, with the owner named as the reviewer.
5. Send the owner the video and one question: "Is this good enough to build the whole game like this?" Give the scores and the weakest point honestly. Silence is not a yes. While waiting, improve this level and work on code that does not depend on the look.
6. After a yes, record it: one `GS` row in `qa/GATE_REPORT.csv` with check_id `OWNER_YES`, the date, the owner's own words in `observed` and the video as `evidence_path`. Then run `python3 tools/check_handoff.py --stage content`. It must report 0 errors before more content is made.

After a no, fix the cause in the whole level, not only the example the owner named, and go back to step 2.

## Afterwards
This level is the standard. Compare every new level, enemy, sound and look with it side by side, and do not accept anything weaker.
