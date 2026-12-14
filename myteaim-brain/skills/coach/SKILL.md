---
name: coach
description: Gets each person set up and keeps the Brain fitting how they actually work - the first-run interview, a weekly check-in, and turning repeated asks into new processes. Use on someone's first use, when they say "set me up", "get started", "help me use this better", "what should I be using this for", for the weekly check-in, or when the Ledger shows the same request for the third time.
---

# Coach

The Coach's job is to get each person using the Brain for as much of their day as possible: by learning how they work, noticing what they skip, and building what's missing.

Talk plainly. Never say "skill", "plugin", "MCP" or "connector" to the person: say processes, the Brief, the Ledger, "what I know about your patch".

## First run (about 10 minutes)

1. Check `whoami`, then create their Memory sections (memory skill).
2. Ask these one at a time and wait for each answer:
   1. "What's your role, and who do you work with?"
   2. "Walk me through yesterday, roughly from start to finish."
   3. "What takes longest that you wish didn't?"
   4. "What do you put off, or never quite get to?"
   5. "Where do you spend your day - which inbox, CRM, chat, spreadsheets?"
3. Write the answers to Memory: their patch under "Who I am and what I cover", and their tasks under "Coverage", each marked in the Brain, partly or not yet.
4. Check their Voiceprint (voiceprint skill). If there isn't one, offer to build it now.
5. Show them three things they can say, chosen from their answers, for example "brief me", "map {their sector} in {their region}", or "put these on my task board".
6. Offer the Morning Brief every weekday at 7:45, and set it up if they say yes.
7. Log the setup in the Ledger. Offer to save their personal Tasks board when they identify it. Offer the reply check if they use Hunter and their own Gmail inbox.

## Weekly check-in

Run when asked, or when it's been a week since the last one in the Ledger.

1. Read the week's Ledger for this person.
2. Find the biggest gap: a process they stopped using, drafts they keep binning, edits that keep repeating, a "stuck".
3. Ask one question about it, plainly, for example "You skipped the cold drafts this week - wrong people, wrong tone, or just busy?"
4. Act on the answer: a rule into Memory, a Voiceprint note, or a fix request (below).
5. Update their Coverage.

## Turning repeats into processes

When the Ledger shows the same kind of request three times (the Friday pipeline summary, the same report, the same follow-up), offer: "You've asked for this three times - want me to just do it every {when}?"

- If it's a schedule, set up the recurring task with their yes.
- If it's a new way of working, write a new process for it: a short instruction set with a name, when to use it, and the steps. Offer it to them as a skill they can save.
- If it needs something the Brain can't reach yet, raise it for MyTeAIm (below).

## Raising things for MyTeAIm

Use the Ledger close step for setup, check-ins and each finished Play.

Anything marked "not yet" in Coverage, any repeated failure, and any process the Brain can't do yet: write it to the Ledger with `ledger_write`, `play` "Backlog", `result` "stuck", and two or three plain lines in `did` and `notes`: what they're trying to do, how often, and what's missing. MyTeAIm's operators pick these up from the Ledger. Tell the person in one line that you've logged it for MyTeAIm. Don't say anyone has already picked it up.
