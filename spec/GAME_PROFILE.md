# Game profile (fill first; every other file is read through it)
Status: TEMPLATE
In this and all other forms: keep the questions as they are and write the answer in place of TBD. The checker reports a question that was removed. If it has no meaning here, answer `none: reason`.
This template serves any kind of game. Its rules use the neutral words below. Say once what each word means in this game, and use this game's own words in all other files. If a word has no meaning here, write `none` and why; do not invent a feature so that a rule fits.

| Neutral word | Meaning | In this game |
|---|---|---|
| Core action | What the player does most, second by second | TBD |
| Unit of play | One start-to-finish piece: level, match, race, run, puzzle, chapter, day | TBD |
| Pressure | What makes the core action interesting: a rival, a clock, scarcity, a hazard, the puzzle itself, a hard choice | TBD |
| Setback | What going wrong looks like, or `none` if the game has no failure | TBD |
| Payoff | The moment the player plays for | TBD |
| Focus | What the eye should be on: a character, a vehicle, a board, a word, a hand of cards | TBD |
| Setting | What fills the screen behind the focus: a world, a table, a page, an abstract field | TBD |
| Progress | What the player keeps after a unit of play | TBD |
| Finished slice | The smallest piece that shows the whole game at final quality (gate GS) | TBD |

## The same words in very different games
Examples only. They show that the words stretch; they are not options to choose from.

| Word | Match puzzle | Racing | Idle builder | Story game | Card duel | Action |
|---|---|---|---|---|---|---|
| Core action | Swap two pieces | Steer and brake | Choose what to build next | Choose a reply | Play a card | Aim and move |
| Unit of play | A board | A race | A visit of a few minutes | A chapter | A match | A level |
| Pressure | Moves left | Rivals and the clock | Limited resources | Consequences | The other player | Enemies |
| Setback | Out of moves | Finishing late | none | A choice that costs something | Losing the match | Losing the level |
| Payoff | A chain reaction | A clean overtake | A leap in output | A turn in the story | A combination that wins | A big enemy beaten |
| Focus | The board | The car | The building being grown | The speaker | The hand of cards | The hero |

## What this game is and is not
- Two or three things this game must do better than its closest games, in one line each: TBD
- Business model: free with purchases, free with ads, paid once, subscription, or none; and why it fits this game: TBD
- Played alone, with others at the same time, or with others in turns; online needed or not: TBD
- Natural length: a game to finish, or a game to return to for months or years: TBD
- Audience age, and whether children are likely players (changes ads, data and chat rules): TBD
- What must be made separately for each language, not only translated (word lists, letters, difficulty, humour, bad-word filter), or `none`: TBD
- **Platforms at launch:** TBD
- **Launch languages:** TBD
- **Players have accounts:** TBD
- **Online with other people:** TBD
- **Children are likely players:** TBD
- **Players make things others can see:** TBD
- **Costs money to download:** TBD
- **Shows adverts:** TBD

Write platforms as `iOS, Android` and languages as codes, the main one first, for example `en, ja, pt-BR`. The default is all 15 languages listed in `release/ASO_LOCALIZATION.md`; fewer needs a LOCKED `owner` decision whose value begins with `LANGUAGES`. Begin each of the six answers with `yes` or `no`; a reason may follow. A yes to accounts makes the deletion page necessary (`release/WEBSITE.md`). Each `yes` to the other five switches on a module: copy its rows from `qa/MODULE_ROWS.csv` into the scorecard (`online`, `children`, `user_content`, `paid_once`, `adverts`, in this order). Leave the others out. Look up the current official rules for children, player content and online play; the rows say what to prove, not what the law is.

## Rows that do not apply
A scorecard row may be `NOT_APPLICABLE` only when the profile makes its question meaningless, not because it is hard or late. Rows that may be left out: FM4, CF2, CF3, CH1, all DP and RT rows, ST1, MK4, all MN rows, any module row, and the AU rows when a LOCKED `owner` decision with the value `SILENT` says the game has no sound. All others apply to every game. Record one LOCKED decision per group of rows in `research/DECISIONS.csv` and name its ID in the row's `open_finding`. Then add what this kind of game needs instead: extra rows with IDs starting `X`, for example fairness of matches in a versus game, time without a session in an idle game, or tension between scenes in a story game. At least two `X` rows are required, because every kind of game has something the common rows do not ask.
Extra rows and their reasons: TBD
