---
name: batch
description: Runs big jobs in batches, now or overnight - mapping 50 or more companies, finding emails for a long list, a large longlist, re-checking a whole watch list. Use whenever a request is too big to finish well in one go (more than about 25 companies, about 50 lookups, or about 30 minutes of work), when the person says "do the rest overnight", and whenever asked to continue a job already started.
---

# Batch

Big jobs fail when they live in one long chat: the work gets lost when the session ends, and nobody can tell what's done. A Batch job keeps everything it needs on a job card, works in small steps, and can be picked up by anyone, at any time - the person now, or the overnight run.

## 1. Size it

Before spending anything:

1. Count the units: companies, people, emails, profiles.
2. Estimate the credits per provider: Hunter about 1 per email found; Lusha 1 per email revealed and 1 per 25 companies searched; Apollo as its plan charges. Web search is free.
3. Check what's left with `credits_status` (free). Do this every time, even when you expect the job to cost nothing. It shows the firm's budget and each provider's remaining credits.
4. Estimate time: roughly 20 companies, or 50 lookups, per batch.
5. Tell the person in three lines: the size, the credits from each provider against what's left, and the time. If it doesn't fit, offer to cut it, top up, or stop at the limit. Wait for their yes before spending.

## 2. Open the job card

Call `job_open`. The card is the checkpoint - write it so a stranger could continue the job from it alone:

- `title`: "{what} · {person's first name}"
- `brief`: the request in the person's words and the installed Play that runs it.
- `rules`: what they liked and didn't, exclusions, spend limits
- `output`: a link to the sheet, if there is one
- `batch_size`: 20
- `batches`: one label per batch, e.g. "Batch 1: items 1-10 (calibration)", "Batch 2: items 11-30"

## 3. Calibrate first

For a new job that needs calibration, run a first batch of 10. Show it to the person, ask what's right and what's wrong, and write the answers to the card's rules with `job_update` before going on. If they're not there, run the calibration batch and stop after that.

## 4. Run the batches

For each batch:

1. Use the installed Play named in the brief and apply its rules. If that Play is unavailable, leave the job intact and tell the person which Play it needs.
2. Leave out anything already in the sheet, already in the person's sent record, or excluded under "Rules so far".
3. Add the rows to the sheet (or the CSV).
4. Tick the batch with `job_update` (`tick_batch`) and add a `comment`: how many found, how many verified, credits used, and anything that failed.
5. If the person is there, give them one line of progress, e.g. "Batch 3 of 6 done - 54 companies, 71 verified emails, 88 Hunter credits so far".

Never redo a ticked batch.

## 5. Stop cleanly

Stop at the end of a batch, never in the middle, when:
- the person leaves or says "do the rest overnight"
- credits fall below what the next batch needs
- a provider's daily cap is reached
- something keeps failing (twice in a row)

Then say where it stands in one line, and offer to finish it later: "Want me to carry on overnight?" With their yes, set up a scheduled task for 01:00 with the prompt `Continue job {job id}`, repeating nightly until the card is done.

## 6. Continue

When asked to continue a job, or when the scheduled task runs: read the card with `job_get` (or find it with `job_list`), start at the first unticked batch, and follow its rules exactly. Don't ask the person anything the card already answers.

## 7. Finish

When every batch is ticked:
1. Close the job card in one `job_update` call: `status` "closed" plus a `comment` with the totals (companies, people, verified emails, drafts ready, what's held and why, credits spent). Never close a card without that comment.
2. Send one message with the totals - companies, people, verified emails, drafts ready, what's held and why - the credits spent, and the link to the sheet.
3. Log the job in the Ledger.
4. Offer to add the companies to their watch list.

Use the Ledger close step at every pause and before the final reply. An overnight run works from its existing job card and does not treat that card as new human intent.
