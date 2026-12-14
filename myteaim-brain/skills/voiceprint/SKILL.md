---
name: voiceprint
description: The entry point for writing as a person in any Brain Play. Choose their message, document or content register, amend their own words, or build the appropriate variation from their examples.
---

# Voiceprint

Every draft under a person's name starts here. When invoked directly, use the Ledger close step before the final reply. A supporting step leaves the close to its parent Play.

## Find the person's Voiceprint

Read the signed-in person's `voiceprint` section in Memory. Use the [v0.3.4 layout](references/voiceprint-format.md): their Core, one Variation, Never, and any available exemplars for that variation. Treat legacy plain notes in the section as Core. No personal profile in a skill or local file takes precedence over Memory. If there is no profile for a message or document, draft plainly and briefly and offer to build it. If there is no exact variation, use Core and the nearest relevant one, say which is missing and offer to build it. An unknown variation must not be presented as tested. Content needs the build and source checks in audience-writing.

## Choose the kind and variation

| Kind | Load |
| --- | --- |
| Email, chat or team message | [Messages](references/messages.md) |
| One-pager, proposal, decision case or brief for a known reader | [Documents](references/docs.md) |
| Post, essay, audience script, newsletter or article | `myteaim-content:audience-writing`, if installed |

A long email still has a recipient. A short public post still needs the content pack. If the person asks for audience writing and the pack cannot be invoked, say “Writing this needs the MyTeAIm content pack” and stop. Follow the content pack's own-source requirement and independent sign-off for every audience draft, including an amended one. Do not show a partial draft while that check is held.

| Variation | Use it for |
| --- | --- |
| `email-cold` | First contact |
| `email-warm` | Someone they've spoken to before |
| `email-client` | A live client or candidate |
| `message-chat` | A chat thread such as WhatsApp |
| `message-team` | Their own team |
| `doc-internal` | A named colleague or internal audience |
| `doc-external` | A client, prospect, partner or forwarded document |
| `post-argument` | A view on their industry |
| `post-proof` | What they did or saw, with evidence |
| `post-short` | A quick take, share or introduction |
| `post-ask` | A request to their network |
| `post-personal` | Their own life, only from their supplied words |
| `article` | Longer writing for a site or newsletter |
| `spoken` | Scripts or a piece to say aloud |

Match any personal variation to its intended situation. Use profile guidance on pictures, length and whether the long piece stays whole. Keep the original variation name when updating an existing profile.

## Save words, a profile or an exemplar

When the person asks to save their words, a voice note or a piece they want to keep, use [source intake](references/source-intake.md) before drafting anything. Their confirmed profile is in `voiceprint` and their dated source rows stay in their own Memory, available from their connected Claude. Personal material is never part of the skill.

## Drafting

1. Get the facts straight: who, what happened, why now, the one next action, and where dates or figures come from. Voice never changes the facts. Never invent a person, date, number, scene or commitment. Put [brackets] where a necessary fact is missing.
2. Apply the shared defaults once: British spelling, straight apostrophes, contractions, and a spaced hyphen instead of an em dash. Join related thoughts naturally rather than clipping them into a row of short sentences. Apply the person's Core and selected variation for shape, register, pictures and length.
3. Check against their Never list before the draft leaves the workflow. The separate checker controls sign-off for content. Messages and documents use their chosen part's register and the Core. Return an unsent draft. Never send or publish as part of preparing it.

## Amend keeps their words

When they supply their own draft and ask to amend, fix or tidy it, keep their wording, order, line breaks and punctuation wherever it works. Change only the requested part or a clear error. Ask about an unclear fact or flag it in brackets instead of rewriting around it. The shared defaults for new writing do not overwrite the person's language in an amendment. Read the original alongside the result and restore any accidental change. Return the corrected text and a short list of only the changes made, with no extra rewrite. For audience pieces, show either the independently checked version and its changes, or the checker findings when held.

## The Loop

When the person changes a draft, compare the two versions. Learn the move (cut, added, moved, shortened or reworded), with its variation. A one-off is not a profile rule. When the same kind of change appears twice in the same variation, add one dated pattern to the existing Edit log with a versioned `memory_update` and log the edit in the Ledger. Reconcile version conflicts against the newest profile. Keep draft text, source text and personal profiles out of the Ledger.

## Building or extending a Voiceprint

Build one variation at a time, with the person's go-ahead.

| To build | Use | Aim for |
| --- | --- | --- |
| Email variations | Their own sent mail through their connected mailbox over 60 to 90 days | 25 or more hand-typed examples |
| Chat and team | Their own sent messages in that register | Mark a one-example register as thin |
| Document variations | Their own internal or external documents | Examples covering each register being built |
| Post variations | Their own posts from a LinkedIn Shares export, links or pasted text | 10 to 20 per variation, weighting recent examples |
| Article | Their own long-form writing and a transcript | Two or three whole pieces they are happy with and a transcript of at least ten minutes |
| Spoken | A transcript of their own speech | Ten minutes or more |

Read only their words, excluding quotations, forwards, calendar replies, bulk sends and reshares. Separate hand-typed from agent-drafted text. Repeated phrases across recipients, abrupt changes in habits, and shifts in punctuation or formatting are clues. Ask the person to identify their examples when unclear. Build long-form from long-form writing and speech. Keep mail and chat examples in their own registers.

Record patterns rather than message content. Cover how they choose and structure an argument, their shape, length, pictures, words, rhythm, punctuation, humour, openings and closings. Count where it helps. Preserve personal exemplar references in the same person's Memory. Leave recipient names and client details out of the profile. Record the date, kind and sample size, mark extrapolation, and note gaps. Hold out several examples to test against, show three drafts across relevant variations and fold in corrections before confirming. Save under `voiceprint` using the [storage layout](references/voiceprint-format.md) and the version read. Preserve existing confirmed sections and log the build.

## Someone else's voice

Read only the signed-in person's Voiceprint from Memory. Use a colleague's Voiceprint only if that colleague shared it explicitly as a file or pasted text for this work. Label it as a draft for the colleague to correct and approve. Keep it out of the recipient's Memory. Do not draft personal-life content for someone else, send as them or publish as them. Record the use in the Ledger with no private profile text.
