# Game design document
Status: TEMPLATE
- Core loop: input → feedback → challenge → outcome → reward → upgrade → next session. Enumerate states and exits, online/offline policy.
- Controls: exact gestures, input arbitration, camera, input feedback, dead zones, accessibility and smallest-screen layouts. Describe active vs automatic tasks.
- First-time user experience: step-by-step first-run script with triggers, objectives, tutorial dismiss/replay, clear success/fail/recovery, no ad/purchase interruption before demonstrated value.
- Content: complete mission/campaign/event list, enemies/obstacles, mechanics taught, encounter spec/caps, AI behavior in game, level composition, win/loss, checkpoints, progression gates and rewards. Include data tables with IDs and quantities; not a count-only wishlist.
- Depth table. Fill before scope is locked; a smaller number than every reference needs a written reason.

| Amount | Ours | Reference 1 | Reference 2 | Reference 3 | Evidence IDs |
|---|---|---|---|---|---|
| Things the player does during a fight (move, aim, swap, ability, dodge), and how often per minute | TBD | | | | |
| Choices offered and taken per run | TBD | | | | |
| Choices that change how the game plays / only raise numbers | TBD | | | | |
| Combinations of two or more choices | TBD | | | | |
| Clearly different ways to win | TBD | | | | |
| Enemy types, tougher versions, bosses (and what each forces the player to do) | TBD | | | | |
| Minutes of play before content repeats | TBD | | | | |
| Things to collect (weapons, outfits, looks), how many are rare, and days for a free player to earn the rarest | TBD | | | | |
| Goals after the last mission; reasons to return tomorrow | TBD | | | | |

- Choices follow one rule: the player should be able to say what is different about this run. Plain number boosts are filler and stay a minority.
- Meta: equipment/upgrades, resources, resource income/spend, unlock prerequisites, path for free player, paid value, replay, save/restore, failed/disconnected session behavior. Specify exact state and balance rules.
- Cast and classes: each playable or enemy character has one job, one passive trait and one ability, each said in a sentence. Colour, shape and badge show the class before any text is read. Enemies use the same badges. If the game has only one hero, write why and what gives variety instead. Every mission must be winnable with each one, shown by simulation.
- Guide: list every mechanic, the moment it is first needed, how the player learns it by doing it, and how to replay it.
- Story/world: told in short, skippable scenes with named characters, stakes, a turn and an ending. Give actual narrative beats, characters, naming, localization and tone. Keep original IP and content appropriate to target rating.
- Each mechanic needs expected outcome, edge cases, reference evidence IDs, implementation contract and acceptance test. Include actual sample run/expected economy totals; calibrate numerical values before lock.
Decisions and exact values: TBD
