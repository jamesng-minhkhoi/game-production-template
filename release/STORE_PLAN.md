# Store plan
Status: READY. This file is process. The list itself is `release/STORE_PLAN.csv`.

## Why this exists
Two games had good instructions for store pages, search words, pictures and video, and none of it was on the plan. The checker only asked at the very end, reports did not mention it, and the owner had to ask. Every game needs this work, whatever kind it is, so it is part of the plan from the first day.

## Rules
1. Every row stays, in every game. Fill `who` for all rows before `--stage handoff`.
2. `start_by` and `done_by` name a checker stage. A row may be done earlier, never later: the checker knows the dates and refuses moved ones.
3. `state` is `NOT_STARTED`, `WORKING`, `WAITING_OWNER`, `BLOCKED`, `DONE` or `NOT_APPLICABLE`.
   - `WAITING_OWNER` needs `waiting_for` (what exactly) and `asked_owner_date`. `BLOCKED` needs `waiting_for`.
   - `DONE` needs `done_date` and a file in `qa/evidence/`. A draft is `WORKING`.
   - `NOT_APPLICABLE` needs the ID of a LOCKED decision in `waiting_for`, and only for PRODUCTS, STORE_BANNER, VIDEO and SOCIAL_AND_PRESS.
4. **Every report to the owner has a store line**: done, working, waiting for the owner, not started, and the next step. The checker prints it at every stage. "Where are we?" is never answered without it.
5. Ask for all owner steps of the coming stage in one message, early. Accounts, testers and contracts take days or weeks.
6. Several branches or helpers: say which version of the game the pictures, video and text belong to. Do not make them from a version that will not ship.

## What may start before the look is final
| Now | After gate GS and the final look |
|---|---|
| Accounts, name and ids, countries, search research, art direction, website, private records, test channels, text drafts, shot list and storyboard | Final screenshots, video and banner, from the build that will ship |

Private records and test uploads need the owner's permission. Nothing here allows a public page, a post, spending or sending for review.
