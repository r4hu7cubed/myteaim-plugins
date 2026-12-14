---
name: task-dump
description: Turn a rough typed or dictated task list into updates on the person's own Tasks board. Use for a task dump, a status change, or a request to see the board.
---

# Task dump

## Open the person's Tasks board

Read their Memory and the personal Tasks doc they confirmed. The board is a single, directly editable document in a connected workspace. Use the saved URL and the signed-in person's own access. If it is missing, ask which personal document to use and keep the proposed edits in the reply until they confirm it. Persist the confirmed board link in Rules with its time zone if known. Use the exact document identifier from the confirmed link. A document found by title alone is not enough.

Read the current doc before each change. Apply targeted edits through the document connector, using its latest revision when supported. Keep unrelated rows, sections, sharing and permissions intact. If it changed during the edit, reread and reconcile the affected rows. Confirm what was written by reading the edited section back.

## Sort and update

| Section | What belongs there |
| --- | --- |
| Active - Me | Work the person is doing themselves |
| Active - Agents | Work already assigned to an agent or explicitly requested for an agent |
| Strategic | Questions to settle and objectives that shape tactical work |
| Waiting On | Someone else's action, with the person and `since YYYY-MM-DD` |
| Done | Checked items with the completion date |

- Match an update to an existing item before adding a row. Keep the person's wording, named people and specified dates or times.
- Represent each task and every sub-point as a checkbox, including nested sub-points. Use `- [ ]` for open and `- [x]` for done.
- When someone says they are waiting now, record today's local date as the first observation. Preserve a recorded date on later updates. Use an earlier date only when they stated it.
- Move a completed item to Done with the stated date or the date they marked it done. Remove an item only when they explicitly ask to drop it.
- Keep drafts with a guessed name, wrong-sounding transcript, ambiguous intended owner, or ambiguous board out of the saved edits until confirmed. Show the guess briefly. A missing optional date stays blank. Skip Someday and Queued sections.

## Close

Use the Ledger close step for each run. Mark tasks already handled here so the same utterance does not create duplicate rows. Show what moved and one short line for any unresolved guess. End with the clickable Tasks board link whenever a board is known. If no board is linked, request the link once.
