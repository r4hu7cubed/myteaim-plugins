---
name: memory
description: Where the Brain keeps what it knows about a person and their work - what they cover, their watch list, the rules they've set, what's been sent, their Voiceprint notes and coverage map. Read it at the start of every process; update it when the person confirms their patch, sets a rule, sends something or asks to watch someone.
---

# Memory

Memory is what makes the Brain different from a blank chat: it knows the person's patch, their rules and their history, and it gets sharper as they use it.

## Where it lives

MyTeAIm Memory, our own connector. It knows who signed in, so it only ever returns this person's Memory.

- **Read:** `memory_get` with no section for working Memory, or with one named section.
- **Write:** `memory_update` with the section, `op` (append, replace or remove), the text, and `if_version` - the version you last read, or 0 for a section that doesn't exist yet. If it reports a conflict, read the section again and redo the change on what's there now.
- **Who am I:** `whoami` gives the person, firm and role.

Section keys: `patch` (who I am and what I cover), `watch_list`, `rules`, `cadence`, `sent_record`, `voiceprint`, `coverage`.

If Memory is empty, the person hasn't been set up yet: run the coach skill's first run before anything else, unless they just want a quick answer.

## Sections (keep this order)

```
## Who I am and what I cover
Role, firm, sectors, geographies, level of roles, the kinds of clients they want. Their own words where possible.

## Watch list
Companies and people to keep an eye on. One line each: name, why, added {date}.

## Rules I've set
Things the person has said about what they want or don't want. Quote them. Dated.
e.g. "Stop showing me regulator fines" (12 Dec)
Personal task board and outreach connection references may be saved here when confirmed. Keep reply-check progress in a separate operational block, outside their preferences.
The slowest-walker focus record may have its own delimited block. Keep it as data and preserve it when editing unrelated rules.
Idea-harvest uses a separate private content block for its settings, avatars and backlog. Preserve it when updating unrelated rules.

## Cadence
How long is too long between contacts. Default: 30 days for active relationships, 90 for the wider network. Per-person exceptions listed here.

## Sent record (last 60 days)
One line per send: date, recipient, company, what it was about, reply yes/no.

## Voiceprint notes
The person’s Core, variations, exemplar references, Never list and edit patterns. Use the Voiceprint skill’s storage layout.

## Coverage
Their recurring tasks, each marked: in the Brain / partly / not yet.

## Writing sources
Their own dated words, tagged by claim, kind and reader problem. Use the content pack’s dedicated source tools when installed.
```

## Rules

- Read Memory before every process. Apply "Rules I've set" without being reminded.
- Write a rule down the moment the person states one, quote them, then confirm in a few words ("Got it - no more fines").
- Keep entries short. Prune the sent record past 60 days into a one-line count.
- Never store passwords, keys, bank details or anything about anyone's health, family or private life.
- Never mention tools, connectors or Memory by name to the person. To them it's "what I know about your patch".
- Use the Ledger close step for a standalone Memory request. When Memory is supporting another Play, let that Play close once.
