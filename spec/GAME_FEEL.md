# Game feel and effects
Status: TEMPLATE
Effects are part of the design, not decoration added at the end. Fill one row per event before building it, renamed to this game's own events (`spec/GAME_PROFILE.md`); add rows the game needs and write `none: reason` in a row whose event cannot happen, and fill every other cell (`Capture` follows when the build exists); `qa/MATURITY_SCORECARD.csv` rows FX1 to FX3 are judged against this table.

| Event | What the player sees | Hears | Feels (vibration, camera, short pause) | Length | Priority when busy | Reduced-motion version | Capture |
|---|---|---|---|---|---|---|---|
| Core action performed: small, normal, best possible | TBD | | | | | | |
| Core action succeeds: easy, hard and hardest case | TBD | | | | | | |
| Payoff: once, several in a row, the biggest one | TBD | | | | | | |
| Setback: small, nearly lost, lost | TBD | | | | | | |
| Pressure announced, arrives, avoided or solved | TBD | | | | | | |
| Reward earned, counted, opened | TBD | | | | | | |
| Upgrade chosen, combination completed | TBD | | | | | | |
| Unit of play completed, first time, new record | TBD | | | | | | |
| Button pressed, refused, screen opened | TBD | | | | | | |
| Nothing happening: home screen, setting, focus | TBD | | | | | | |

Every important event needs four parts, or a written reason for leaving one out: **anticipation** (something shows it is about to happen), **the moment** (a clear change of shape, light or position), **the reaction** (what was touched answers), and **the after-effect** (something stays a moment, then clears). Picture, sound and vibration grow together with the size of the event. Compare small, medium and large side by side: a player must be able to rank them with the sound off, and again with the picture off.

Choose the material from the game's own world and mood. A physical action game may need flash, flying pieces, smoke and a low thump; a word game may need a crisp click, a small lift and a warm chord. Loud is not the same as good: the target is the feel of the closest leading games, not the largest effect.

Rules
- Progress must be visible: what the player has gained changes what they see, not only a number.
- Camera shake is short, fades fast, and can be switched off. Short pauses are used for the biggest events only.
- Warnings always draw above rewards and decoration. No full-screen flashing.
- Set a limit on effects at once, then test at that limit on the slowest phone.
