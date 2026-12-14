---
name: morning-brief
description: Prepare today's brief with the person's due Hunter follow-ups and Voiceprint drafts, plus mail, meetings and tasks that need them. Use when asked to brief them or during their scheduled Morning Brief.
---

# Morning Brief

Read Memory. Use the person's confirmed time zone to find today's date and look back to the last Morning Brief for inbox and task changes. On Mondays without a previous brief, look back to Friday morning. If the person is new, run the Coach first when they are present.

If there is a saved slowest walker, use the read-only path in the slowest-walker skill's focus record. Put the pace-setting step and saved next action on one line above the brief. Use today's wording only when the action was set today in their time zone. An older weekly action keeps its original date. An expired daily focus is omitted. The brief does not change the goal.

## Needs you

Read the person's own connected inbox, calendar and Tasks board when available. Surface unanswered requests that need them, changed tasks assigned to them, and today's and tomorrow's meetings. Skip newsletters and automated notices. Add a short prep line for each meeting and draft any reply in the person's Voiceprint. If the reply check already drafted a message, link to or reuse it rather than drafting it twice.

## Due today in Hunter

1. Use Hunter's List Custom Attributes to resolve the exact slugs for Domain, Temperature, Next Action and Next Action Date. Do not guess the slugs or add attributes. For a shared Hunter team, use List Leads with the Domain custom-attribute filter for the confirmed domain assigned to this person's sending mailbox. Check the returned Domain before showing the lead. Paginate within that scope. If the assignment or required fields are missing, report what needs connecting without reading an unfiltered team list.
2. Read each lead's stored next action and next action date. Compare date-only values directly with today in the person's time zone. Convert timed values to that zone first. Group leads with a concrete action into due today and overdue. Skip blank or unclear dates and future actions. Show the stored temperature on due-today entries when present.
3. For each due contact, give their name, company, exact next action and why it's due, with a link to the lead where available. For a message action, prepare a draft in their Voiceprint using the established thread or sourced context. For a call, prepare an opener. For another action, show the prepared next step. If an address or the context is insufficient, show what's held instead of claiming a draft is ready. Never guess a recipient or use enrichment to fill a missing field during the brief.
4. Add an **Overdue** group under **Due today in Hunter** if any action was due before today. Sort by due date, oldest first. Give the name, company, action and original due date on one line per lead. Show the oldest 10 and a count of any additional overdue leads. Do not draft for this group. Show it even when nothing is due today.
5. Keep each due-today contact visible. If the chat summary would be too long, link a private detail view the person owns. Do not silently drop leads or widen the scope. The brief reads Hunter and leaves the lead, its date and its sequence unchanged.

## Open deals

Use the same Hunter Domain scope and pagination as the follow-ups section. Resolve Stage and Stage date using List Custom Attributes. Read the stage contract in deal-update. Show all scoped leads whose stage is in that contract and is not in its closed list. Show the lead, company, stage and whole calendar days since the stage date in the person's time zone, longest first. Put a lead with a missing or invalid stage date last and say what needs fixing. Never invent an age or count a future date as zero days. Ask once, **“Has anything moved?”** A stated answer routes through deal-update. Reading the brief alone does not change any stage.

## Deliver

Use **Needs you**, **Due today in Hunter**, **Open deals**, and **Today** where there is content. Show what is actually ready. After a successful read with no due-today entries, say so and show any overdue entries. If Hunter could not be read, say which connection or field needs attention.

After assembling the brief, use the Morning Brief workflow in `myteaim-content:idea-harvest` only if that installed skill is available. It owns the pending backlog alert and the single reserved story question. Without it, deliver the ordinary brief.

Keep drafts unsent until the person approves the exact message and recipient. Use one To, an existing correspondence address or a recently verified one. Never send on a schedule. For sent, edited or binned drafts, keep the existing Memory and Ledger records. Use the Ledger close step before returning the brief, including for a scheduled run.

On the first run, offer the person a weekday brief at 7:45 in their time zone. Create a personal recurring schedule when they agree and the scheduler is available.
