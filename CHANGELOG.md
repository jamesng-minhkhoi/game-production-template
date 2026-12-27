# Template changes
## 1.5 (2026-12-27)
Reason: a check against the full list of what the owner had to correct by hand on the first game. Most of look, sound and content was already covered; collecting and store art upkeep were not.
- New scorecard row MN4 (something rare to want, and a collection page). RT4 no longer forbids long prices for rare extras.
- Store art: on the board from day one, owner approval before upload, both picture directions compared, checked again for every update (MK2).
- Test runs are muted. Intake question 14. Lessons L26 to L29.
## 1.4 (2026-12-27)
Reason: after version 1.0 went to the stores, the owner still had to point out by hand that the HUD looked AI-made, the cast had no clear roles, the player only steered, the content lasted a day or two, and the designs were impossible to follow.
- New scorecard rows: UI5 (made by hand), UI6 (designed by moment), CH1 (cast and classes), CF3 (things to do in a fight), RT5 (how long it lasts). The first-level gate now needs UI5.
- HUD_UI_BIBLE: design by moment; how to avoid the generated look. Picture generators make sketches, final UI parts are modelled or drawn.
- MATURITY_LOOP: what to do when a look is rejected. AGENTS: one board for the owner, look approval before building, corrections are patterns.
- Owner intake: lifespan and ranked play, backup tools, what to review. Lessons L17 to L25.
## 1.3 (2026-12-26)
Reason: the same game still reached the store stage with script-made sound, weak effects and environments, a late shop and rejected store pictures. Rules existed for some of these, but nothing stopped the work. The owner chose the answers: free licensed sound libraries, one finished level first, and prevention of cheap look and sound, late shop and time spent on small fixes.
- New gate GS in `qa/FIRST_LEVEL_GATE.md` and a new checker stage, `--stage content`.
- New scorecard rows: VA4, AU3, MN1, MN2, MN3, MK5. New columns: `source_type` and `source_url` for sounds, `player_visible_change` for rounds.
- Sound source rule; layers every hit needs; work order; store picture quality bar.
## 1.2 (2026-12-25)
Reason: in the first game made with this template, the owner had to ask separately for effects, a guide, languages, a story, better art, a better HUD and more depth.
- New: `qa/MATURITY_LOOP.md`, `qa/MATURITY_SCORECARD.csv` (40 checks), `qa/ROUND_LOG.csv`, `spec/GAME_FEEL.md`, `spec/OWNER_INTAKE.md`, `research/LESSONS.md`, `tools/update_manifest.py`.
- New gate GM. The checker refuses `--stage handoff` until targets are set from references, and `--stage release` until the loop's stop rule is met with files in `qa/evidence/round-N/`. An independent agent tried to cheat the first version and succeeded; those holes are closed.
- Scope limits must be compared with real games before they are locked. A depth table was added to GAME_DESIGN.
- Research is one list of 20 games with at least five studied in depth per decision, instead of 20 new games for every decision, which nobody completed honestly.
- Look and HUD options come before building; one approved scene comes before all other art; store pictures come last.
