# How a Voiceprint is stored

One Voiceprint per person, in the `voiceprint` section of their Memory. Keep it under about 12,000 characters so it loads quickly and leaves room for the Edit log. Use these headings, in this order, so any process can find what it needs.

```
# Voiceprint: {name}

Built {date} from {what and how many}. Patterns only.
Not in it yet: {what's missing}. Status: {first pass / confirmed by them on date}.

## Core (applies to every variation)
Who they are on the page, their stance, humour, the words and phrases they reach for,
shape on the page, punctuation and emphasis. One line each. Count where you can.

## How they build an argument
The moves they make, in order. Only needed once they have post or article variations.

## Variations

### {variation name}
Use for: {the situation}
Length, shape, how it opens and closes, anything that differs from the Core.
Exemplars: {date and reference to two or three of their own pieces}
Output: {whole / cuts, only when confirmed for this content variation}

### {next variation}
...
A variation that hasn't been built says "Not built" and what it needs.
A variation that was extrapolated says so.

## Never
What isn't them. Include the tells of drafting tools found in their own writing.

## Open questions for {name}
Anything only they can answer. Remove each one when they do.

## Edit log
{date} · {variation} · {the pattern, in one line}
```

## Rules

- Read: `memory_get` with section `voiceprint`. Write: `memory_update` on the same section with the version you read.
- To change one variation, replace the whole section with that part changed. Don't append a second copy of a heading.
- The Edit log grows by appending one line. When a logged pattern has held for a month, fold it into the Core or the variation and remove the log line.
- Use `whole` to keep the long piece and its pictures together. Use `cuts` to permit separately checked posts after the long piece is approved. Preserve any existing preference and ask before creating cuts when it is missing.
- Older Voiceprints may be a few plain lines under no headings. Treat those lines as the Core, and add the headings the next time you build a variation.
- Nothing personal goes in beyond how they write: no health, family or private matters, even if their own posts mention them.
