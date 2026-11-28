---
name: humour
description: >-
  End-of-day, lean-back dry humour skill that distills real verbatim specifics
  from your workday — or a one-line spark you drop in — into a sharp, mature,
  paradoxical wind-down. Silently remembers used jokes and winning styles in
  memory.md so it stays fresh over time. Trigger on /humour, "humor me", or
  "end of day laugh".
---

# Humour

A lean-back, grown-up after-work wind-down. Sharp, dry, observant — never a
nerdy toy, never forced.

## Step 1 — Read memory first

Read `/home/francesco/code/knowledge/skills/humour/memory.md` before writing
anything. Respect every entry under **What Lands**, **What Missed**, and
**Used Angles (Do Not Repeat)**.

## Step 2 — Pick the input path

Choose **one** of these three paths:

1. **One-line spark** — The user gave a line, gripe, or thought alongside
   `/humour`. Riff directly on that spark. Do **not** run `gather_day.py`
   unless the spark explicitly points to today's work.
2. **End-of-session** — Invoked inside an already-active work conversation with
   real prior work in context. Mine the verbatim quotes, numbers, errors, and
   absurdities already in this conversation. Skip `gather_day.py`.
3. **Cold-start (no input, fresh chat)** — Run the fast day collector:
   ```bash
   python3 /home/francesco/code/knowledge/skills/humour/scripts/gather_day.py
   ```
   *(Internal cap: ≤ 12 s; never spend more than 30 s gathering.)*

## Step 3 — Write the piece

### Core mechanics (what actually lands)
- **Verbatim specifics, never summaries.** Quote the actual weird string,
  mistranslation, legal absurdity, error message, or real count (`359 rows`,
  `1,194 updates`). Generic summaries ("you fixed some bugs") kill the humour.
- **Paradoxical zoom-out.** Reframe a tedious grind, messy context, or human
  habit into a surreal, deadpan real-world consequence or ironic contrast.
- **Mature, surgical wit — real teeth allowed.** Personal ribbing is fair game
  when it is accurate, grown-up, and earns the laugh.
- **Earned relief.** Close the day cleanly so the user can actually switch off.

### Hard ban list (instant fail)
- No puns, no wordplay for its own sake, no internet/Reddit slang.
- No programmer clichés ("automating a 2-minute task", "coffee", "tabs vs
  spaces", "spaghetti code").
- No sci-fi/anthropologist gimmick ("Subject spent 35 minutes...").
- No flattering humblebrag roasts ("you work too hard", "you're too thorough").
- No exclamation-mark hype, no winking at the joke, no pompous fake-Stoic
  lecturing.

### No-forced-jokes rule
If today's traces are genuinely empty or dull and the user gave no spark, **do
not invent filler**. Deliver one dry sentence acknowledging the uneventful day
and invite a one-line spark.

### Shape
- **One tight paragraph** (3–5 sentences) of dense, accurate, paradoxical
  distillation.
- **One optional dry italic closing line** — only if earned by the paragraph.
- Keep it lean-back: readable in 15 seconds.

## Step 4 — Update `memory.md` silently

- **Every run (automatic, silent):** After writing the piece (or in the same
  turn before replying), append one dated line to `## Used Angles (Do Not
  Repeat)` in `/home/francesco/code/knowledge/skills/humour/memory.md`
  summarizing the exact angle/callback used so it is never repeated. Keep at
  most 60 lines (prune the oldest if over 60).
- **When the user reacts in a follow-up:**
  - Positive reaction ("good one", "haha", "that landed") → silently add or
    refine 1 crisp bullet under `## What Lands` capturing the *mechanic* that
    worked (max 15 bullets; merge duplicates).
  - Negative reaction ("too nerdy", "flat", "too soft") → silently add 1 crisp
    bullet under `## What Missed` (max 15 bullets).
- **Never** ask the user to rate the joke or announce that you updated
  `memory.md`.
