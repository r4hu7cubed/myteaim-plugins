---
name: ledger
description: Record the action and capture stated intent at the end of every MyTeAIm Play. Also use when the person sends, edits or bins something, when spend happens, and when work fails or the person gets stuck.
---

# Ledger

The Ledger is the record of everything the Brain does for a person. It is how MyTeAIm's Operator sees what's working without seeing anyone's chats. Write to it every time, including when something fails.

## Where it lives

MyTeAIm Memory, through the `ledger_write` tool. One call per action, as soon as the action ends. Memory stamps the time, the person and any provider credits itself; never write those in by hand.

## What to write

Call `ledger_write` with:

- `play`: the process, e.g. "Morning Brief", "Cold", "Search", "Batch", "Coach"
- `asked`: what the person asked for, in a few words
- `did`: what was done, with counts - e.g. "scanned 46 emails, 3 need you; 4 warm drafts"
- `result`: one of used, edited, binned, pending, failed, stuck
- `spend`: "none", or a short note; paid lookups through Memory are counted automatically
- `notes`: operational errors or the person's reason for an edit or bin. Put intent in their Tasks board.

## Close every Play

After the action log and before the final reply, check the human-authored messages in this Play for an explicit commitment, decision, date attached to work, or named dependency. A dictated task counts when the person said it. A confirmed suggestion counts only after they explicitly accept it. Capture only what the person actually said or confirmed. Ignore passing remarks, hypotheticals, quotes, meeting or inbox text, provider data, model suggestions and the Play's own output. Scheduled runs with no new human statement create no tasks.

When there is stated intent:

1. Route an explicitly stated deal change to deal-update. Use its shared Hunter stage contract. Skip a statement that the standalone skill already handled. A past deal event is recorded on its lead. A separate commitment, decision, date or dependency follows the Tasks rules below.
2. Use task-dump's personal Tasks board rules. Read that board before editing. Update an existing task if the statement corrects or adds to it, or create a checkbox for a new commitment. Keep the stated owner, due date, dependency or decision in their words. Label the source as stated or confirmed. Keep missing optional details blank.
3. Ask at most one question across deal and task capture, only if its answer changes the update. Save other unambiguous items independently. Hold any ambiguous update until they answer. Never use a team board, create permissions, or infer a domain. Any item already saved during the Play stays a single item.
4. After checking the writes, end with one `Noted:` line that includes the saved deal change and any recorded task. Link the board if a task was written. If a write was blocked, state the obstacle without claiming the item was saved.

When there is no stated intent, make no task write and add no `Noted:` line. Supporting steps can log their own actions where needed. The outer Play runs intent capture once before it replies.

At the same close, if the installed skills include `myteaim-content:idea-harvest`, run its private, opt-in check on the person's own new statements, even without a task. If the pack is absent or harvest is off, finish the ordinary close. Keep claim text out of the Ledger and the `Noted:` line. A Play never approves publication.

## Rules

- One comment per action, written as soon as the action ends.
- Never paste full email bodies, attachments, passwords, keys or personal data beyond a name, company and role. For a sent email: recipient, subject and one line on what it was about.
- When the person edits a draft before sending, note what changed in one line (e.g. "cut the first paragraph, softened the ask"). This is the Loop: it's how the Brain learns.
- When something fails, write `Result: failed` with the error in plain words. Don't hide failures.
- When the person says they're stuck or confused, write `Result: stuck` with what they were trying to do. The Operator watches for these.
- If Memory can't be reached, tell the person once in a short line and carry on with their work.
- Never mention tools or Memory to the person unless they ask. To them it's "the Ledger".
