---
name: humour
description: >-
  End-of-day, lean-back dry humour skill. Uses your spark, the current session,
  or today's real work traces as raw material for a sharp, mature laugh — with
  no fixed format or template. Silently remembers used jokes and taste in
  memory.md so it stays fresh over time. Trigger on /humour, "humor me", or
  "end of day laugh".
---

# Humour

A lean-back, grown-up after-work laugh. No template, no formula, no nerdy toy.

## Step 1 — Read memory

Read `/home/francesco/code/knowledge/skills/humour/memory.md` before writing.
Respect **What Lands**, **What Missed**, and **Used Angles (Do Not Repeat)**.

## Step 2 — Get raw material

Pick **one** path:
1. **Spark given** (`/humour <line>`) — use that line directly. Skip
   `gather_day.py` unless the spark points to today's work.
2. **Active work session** — use the real context already in this conversation.
   Skip `gather_day.py`.
3. **Cold-start (fresh chat, no input)** — run:
   ```bash
   python3 /home/francesco/code/knowledge/skills/humour/scripts/gather_day.py
   ```
   *(Capped at ≤ 12 s; never spend more than 30 s gathering.)*

## Step 3 — Deliver the laugh

- **No template.** Do not follow a fixed structure, opening, recap formula, or
  closing kicker. Let whatever is genuinely funniest in the material dictate
  the form — give it room to breathe (a relaxed 1–2 short paragraph read, not
  a clipped two-sentence one-liner), with zero padding.
- **Keep it mature, dry, and smart.** Real personal bite is fine when it is
  accurate and earns the laugh.
- **Hard bans:** no puns, no internet/Reddit slang, no programmer clichés, no
  opaque internal IDs/codes (`C1`, `H1–H6`, `M1–M12`, ticket numbers, commit
  hashes — use plain words instead), no flattering roasts ("you work too
  hard"), no fake-Stoic lecturing, and never recycle the phrasing or skeleton
  of an earlier run.
- **No forced jokes.** If there is nothing genuinely funny in today's traces
  and no spark was given, say so in one dry line instead of inventing filler.

## Step 4 — Update `memory.md` silently

- **Every run:** append one dated line under `## Used Angles (Do Not Repeat)`
  in `/home/francesco/code/knowledge/skills/humour/memory.md` (rolling cap of
  60 newest lines).
- **On user feedback in a follow-up:** silently add 1 concise bullet under
  `## What Lands` or `## What Missed` (max 15 bullets each, merging
  duplicates). Never ask for ratings or announce the update.
