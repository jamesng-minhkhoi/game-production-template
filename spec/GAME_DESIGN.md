# Game design document
Status: TEMPLATE
Read `spec/GAME_PROFILE.md` first and replace the neutral words here with this game's own.
- Core loop: input → feedback → challenge → outcome → reward → upgrade → next session. Enumerate states and exits, online/offline policy.
- Controls: exact gestures, input arbitration, camera, input feedback, dead zones, accessibility and smallest-screen layouts. Describe active vs automatic tasks.
- First-time user experience: read `research/FIRST_MINUTES.md`, then plan every step in `spec/FIRST_STEPS.csv`: easier first, then shown on the real object, then a free way on for a stuck player. Also write the step-by-step first-run script with triggers, objectives, tutorial dismiss/replay, clear success/fail/recovery, no ad/purchase interruption before demonstrated value.
- Content: complete list of units of play and events, kinds of pressure, mechanics taught, exact rules and limits, how computer players or systems behave, results, points to resume from, what unlocks when, and rewards; leave out what the game does not have. Include data tables with IDs and quantities; not a count-only wishlist.
- Depth table. Fill every cell before scope is locked, or write `none: reason` in a row that has no meaning here; a smaller number than every reference needs a written reason.

| Amount | Ours | Reference 1 | Reference 2 | Reference 3 | Evidence IDs |
|---|---|---|---|---|---|
| Things the player does and decides during play, and how often per minute | TBD | | | | |
| Choices offered and taken per run | TBD | | | | |
| Choices that change how the game plays / only raise numbers | TBD | | | | |
| Combinations of two or more choices | TBD | | | | |
| Clearly different ways to succeed | TBD | | | | |
| Kinds of pressure and their harder versions (and what each forces the player to do) | TBD | | | | |
| Minutes of play before content repeats | TBD | | | | |
| Things to collect or complete, how many are rare, and days for a free player to earn the rarest | TBD | | | | |
| Goals after the main content; reasons to return tomorrow | TBD | | | | |

- If the game offers choices, the player should be able to say what is different because of them. Choices that only raise a number are filler and stay a minority.
- Meta: equipment/upgrades, resources, resource income/spend, unlock prerequisites, path for free player, paid value, replay, save/restore, failed/disconnected session behavior. Specify exact state and balance rules.
- Cast and roles, if the game has several characters, vehicles or sets: each has one clear role that can be said in a sentence and shows in how it plays, talks or looks, whichever matters in this game. Shape and colour show it before any text is read. If there is only one, or none, write what gives variety instead. All content must be possible with each one, shown by simulation.
- Guide: list every mechanic, the moment it is first needed, how the player learns it by doing it, and how to replay it.
- Story or theme, as much as this kind of game carries. If there is a story: short, skippable scenes with named characters, stakes, a turn and an ending. Give actual narrative beats, characters, naming, localization and tone. Keep original IP and content appropriate to target rating.
- Each mechanic needs expected outcome, edge cases, reference evidence IDs, implementation contract and acceptance test. Include actual sample run/expected economy totals; calibrate numerical values before lock.
Decisions and exact values: TBD
