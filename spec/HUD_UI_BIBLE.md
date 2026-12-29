# HUD/UI/UX Bible (mandatory production gate)
Status: TEMPLATE
Use the words of `spec/GAME_PROFILE.md`.
## Reference matrix
Inspect actual screenshots/footage from at least five titles of the project list, in depth and at real phone size. Label platform/viewport/date, observed control patterns and what not to copy. Derive visual hierarchy and why; compare at least two layout approaches, use the chosen design's reference IDs. Provide annotated wireframes and polished target captures at real game aspect ratios, not just a moodboard.
## Choose the look before building
Show the owner two or three finished options for the live HUD, home screen, choice screen and shop, at real size with real text, each with its idea and drawback. Options differ in idea, not only in color. Record the choice. Frames, buttons and icons must look made for this game; default engine controls and generic app styling fail UI3.
While designing, always check the longest language, a language with thick characters (Chinese, Japanese or Korean, if supported) and large text, not only English.
## Design by moment, not by style
Before drawing, write one line for each moment (calm, under pressure, something ready to use, close to a setback, choosing, buying; use this game's own): what the player must know, what they must do, what they should feel. Every element on screen answers one of these; remove the rest. A style is judged only after this works. If a current look exists, start from what the owner likes in it and raise its craft. Do not replace it unless the owner asks.
## Made with intent (row UI5)
The interface looks as if one person decided every part of it, for this game. That can be carved wood, or plain type on an empty page. Rules:
- **Belongs to the setting.** In a game with a drawn or built world, it shares that world's shapes, edges, light and amount of detail. In a flat or typographic game, spacing, type and colour carry it, and adding material would be the mistake. Design it on real game frames, never on an empty background.
- **One finished button first.** Finish it in every state (rest, pressed, chosen, disabled, too expensive) and get a yes. All others are built from it.
- **One idea per piece, taken from its job, plus one small detail with a reason.** Everything else stays plain. Shine, wear and shadow go only where the eye should go.
- **Picture generators make sketches only.** Final parts are modelled or drawn as separate, editable assets from one source file, with real text on top. A painting cut into pieces is not a UI kit.
- **Tells that fail the row in any game:** glow or gloss on everything; line weight, spacing or corner shape that changes between pieces; ornament without a purpose; a default look that could belong to any app.
- **Further tells in a game with a drawn world:** trim repeated like wallpaper; the same bevel on every piece; realistic texture over a stylised world; light from different sides; soft shadows where the world has hard ones; more wear or more softness than the world has.
- Ask a reviewer who does not know how it was made: "Which parts look generated, and why?" Any named part is fixed.
## Popups are things, not boxes (row UI7, gate GU)
Read `research/UI_CRAFT.md`, then fill `spec/UI_MOMENTS.csv` before drawing. Each popup is a thing from this game's world with one detail of its own, shows a picture of what it is about, and has one loudest control, which is never the dangerous one. One shared frame with different text fails, however well the frame is made. Nothing is styled in the engine before `qa/UI_LOOK_GATE.md` passes.
## Screen inventory and state contract
For each screen list ID, purpose, entrance/exit, route/modal, reference IDs, annotated layout with coordinates relative to safe area, all buttons/actions, data/format, default/empty/loading/locked/disabled/pressed/failure/offline, localization and accessibility, performance, acceptance screenshot. Include home, tutorial, choosing what to play, live play, paused, results, settings, errors, resume, and, where the game has them, upgrades, collection, shop, consent and purchase states. Settings always hold the choice of language when the game has more than one (`release/ASO_LOCALIZATION.md`, "Changing the language").
## Live HUD spec
Record camera-safe gameplay zone, fixed anchors, exact size/spacing tokens derived from smallest supported device, art style, reading order. Specify each indicator the game needs, such as resources, goal, time, score or condition (what and when), input zones and conflict priority, control feedback, warnings, markers for what matters next, tutorials, pause, map/minimap only when needed. Annotate peak action: nothing important hidden, readable text in all backdrops, no accidental IAP controls, overlays cannot consume play input. Define state transitions and animations, number formatting, color-blind redundant cues, scalable text, touch hit areas and safe-area behavior per platform. HUD is runtime UI, not an AI-painted image.
## Design system
Token table: font family/license, type role/size/weight/line-height, color semantic roles, spacing/grid, border/shadow/material, icons, button states, panels/dialogs, motion curves/durations, safe-area constraints. Produce source files, reusable components and interactive rules; specify language stress and layout tests. No arbitrary style mix or clutter.
## QA
Side-by-side approved target vs real build captures at minimum/current phones and supported tablets/foldables; actual touch tests for all controls, interruption, modal/input priority, localization, dark/bright background, accessibility and frame rate. Review at normal handset scale, not just enlarged screenshots. Measure with agreed thresholds; do not claim pixel fidelity without visual comparison.
Screen/state matrix, annotated wireframes, token tables, thresholds and decisions: TBD
