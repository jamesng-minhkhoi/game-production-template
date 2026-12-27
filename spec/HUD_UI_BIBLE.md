# HUD/UI/UX Bible (mandatory production gate)
Status: TEMPLATE
## Reference matrix
Inspect actual screenshots/footage from at least five titles of the project list, in depth and at real phone size. Label platform/viewport/date, observed control patterns and what not to copy. Derive visual hierarchy and why; compare at least two layout approaches, use the chosen design's reference IDs. Provide annotated wireframes and polished target captures at real game aspect ratios, not just a moodboard.
## Choose the look before building
Show the owner two or three finished options for the live HUD, home screen, choice screen and shop, at real size with real text, each with its idea and drawback. Options differ in idea, not only in color. Record the choice. Frames, buttons and icons must look made for this game's world; default engine controls and generic app styling fail UI3.
While designing, always check the longest language, a language with thick characters (Chinese, Japanese or Korean, if supported) and large text, not only English.
## Design by moment, not by style
Before drawing, write one line for each moment (calm, fight, ability ready, nearly dead, choosing, buying): what the player must know, what they must do, what they should feel. Every element on screen answers one of these; remove the rest. A style is judged only after this works. If a current look exists, start from what the owner likes in it and raise its craft. Do not replace it unless the owner asks.
## Made by hand (row UI5)
The interface looks as if the artist of the world made it. Rules:
- **Same material as the world.** Same number of planes, same edges, same light direction and same amount of detail as the final ships, characters and props. Design it on real game frames, never on an empty background.
- **One finished button first.** Finish it in every state (rest, pressed, chosen, disabled, too expensive) and get a yes. All others are built from it.
- **One idea per piece, taken from its job, plus one small detail with a reason.** Everything else stays plain. Shine, wear and shadow go only where the eye should go.
- **Picture generators make sketches only.** Final parts are modelled or drawn as separate, editable assets from one source file, with real text on top. A painting cut into pieces is not a UI kit.
- **Tells that fail the row:** glow or gloss on everything; bolts, rivets or trim repeated like wallpaper; the same bevel on every piece; realistic texture over a stylised world; light from different sides; line weight or corner shape that changes between pieces; symmetrical ornament without a purpose; blurred shadows where the world has hard ones.
- Neither worn and dirty nor soft and toy-like, unless the world is.
- Ask a reviewer who does not know how it was made: "Which parts look generated, and why?" Any named part is fixed.
## Screen inventory and state contract
For each screen list ID, purpose, entrance/exit, route/modal, reference IDs, annotated layout with coordinates relative to safe area, all buttons/actions, data/format, default/empty/loading/locked/disabled/pressed/failure/offline, localization and accessibility, performance, acceptance screenshot. Include home/harbor/hub, tutorial, mission selection, live battle, paused, win/loss, upgrade/inventory, shop/offer, settings, ad consent, purchase pending/restored/refund, errors, resume. Omit only justified irrelevant screens.
## Live HUD spec
Record camera-safe gameplay zone, fixed anchors, exact size/spacing tokens derived from smallest supported device, art style, reading order. Specify each health/shield/resource/objective/wave/time/score indicator (what and when), input zones and conflict priority, control feedback, threat indicators, damage and target markers, tutorials, pause, map/minimap only when needed. Annotate peak action: no obscured threats/targets, readable text in all backdrops, no accidental IAP controls, overlays cannot consume steering input. Define state transitions and animations, number formatting, color-blind redundant cues, scalable text, touch hit areas and safe-area behavior per platform. HUD is runtime UI, not an AI-painted image.
## Design system
Token table: font family/license, type role/size/weight/line-height, color semantic roles, spacing/grid, border/shadow/material, icons, button states, panels/dialogs, motion curves/durations, safe-area constraints. Produce source files, reusable components and interactive rules; specify language stress and layout tests. No arbitrary style mix or clutter.
## QA
Side-by-side approved target vs real build captures at minimum/current phones and supported tablets/foldables; actual touch tests for all controls, interruption, modal/input priority, localization, dark/bright background, accessibility and frame rate. Review at normal handset scale, not just enlarged screenshots. Measure with agreed thresholds; do not claim pixel fidelity without visual comparison.
Screen/state matrix, annotated wireframes, token tables, thresholds and decisions: TBD
