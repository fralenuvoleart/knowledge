#!/usr/bin/env python3
"""Fast, bounded collector of today's real work traces for /humour cold-start.

Scans (within a strict 12s time budget and ~6.5 KB output cap):
1. Recent Antigravity conversation transcripts from the last 24h.
2. Git commits and short diff stats across ~/code/* from the last 24h.
3. Recently modified notes in ~/code/knowledge/ from the last 24h.
"""

from __future__ import annotations

import argparse
import json
import os
import re
import subprocess
import sys
import time
from pathlib import Path

DEADLINE = time.monotonic() + 12.0
MAX_OUTPUT_BYTES = 6500
LOOKBACK_SECONDS = 24 * 3600

HOME = Path.home()
CODE_DIR = HOME / "code"
KNOWLEDGE_DIR = CODE_DIR / "knowledge"
BRAIN_DIR = HOME / ".gemini" / "antigravity" / "brain"

TAG_RE = re.compile(r"<(USER_REQUEST|ADDITIONAL_METADATA|SYSTEM_MESSAGE)>.*?</\1>", re.S)
WS_RE = re.compile(r"\s+")


def time_left() -> float:
    return DEADLINE - time.monotonic()


def clean_text(text: str, limit: int = 240) -> str:
    if not text:
        return ""
    # Extract inner USER_REQUEST if wrapped
    m = re.search(r"<USER_REQUEST>\s*(.*?)\s*</USER_REQUEST>", text, re.S)
    if m:
        text = m.group(1)
    else:
        text = TAG_RE.sub(" ", text)
    text = WS_RE.sub(" ", text).strip()
    if len(text) > limit:
        return text[: limit - 1].rstrip() + "…"
    return text


def run_git(repo: Path, args: list[str], timeout: float = 2.0) -> str:
    if time_left() <= 0.5:
        return ""
    try:
        res = subprocess.run(
            ["git", "-C", str(repo), *args],
            capture_output=True,
            text=True,
            timeout=min(timeout, max(0.5, time_left())),
        )
        return res.stdout.strip() if res.returncode == 0 else ""
    except (subprocess.TimeoutExpired, OSError):
        return ""


def collect_git() -> list[str]:
    lines: list[str] = []
    if not CODE_DIR.is_dir():
        return lines
    for entry in sorted(CODE_DIR.iterdir()):
        if time_left() <= 3.0:
            break
        if not entry.is_dir() or not (entry / ".git").exists():
            continue
        log = run_git(
            entry,
            ["log", "--since=24 hours ago", "--pretty=format:%h %s", "--shortstat", "-n", "8"],
        )
        status = run_git(entry, ["status", "--short"])
        if not log and not status:
            continue
        lines.append(f"[{entry.name}]")
        if log:
            for row in log.splitlines()[:14]:
                if row.strip():
                    lines.append(f"  {row.strip()}")
        if status:
            dirty = [r.strip() for r in status.splitlines()[:6] if r.strip()]
            if dirty:
                lines.append("  dirty: " + ", ".join(dirty))
    return lines


def collect_knowledge_notes() -> list[str]:
    lines: list[str] = []
    if not KNOWLEDGE_DIR.is_dir():
        return lines
    cutoff = time.time() - LOOKBACK_SECONDS
    candidates: list[tuple[float, Path]] = []
    for p in KNOWLEDGE_DIR.rglob("*.md"):
        if ".git" in p.parts or "skills" in p.parts:
            continue
        try:
            mtime = p.stat().st_mtime
        except OSError:
            continue
        if mtime >= cutoff:
            candidates.append((mtime, p))
    candidates.sort(reverse=True)
    for _, p in candidates[:5]:
        if time_left() <= 2.0:
            break
        rel = p.relative_to(KNOWLEDGE_DIR)
        try:
            text = p.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        non_empty = [ln.strip() for ln in text.splitlines() if ln.strip() and not ln.startswith("#")]
        snippet = clean_text(" | ".join(non_empty[:4]), limit=220)
        if snippet:
            lines.append(f"- {rel}: {snippet}")
    return lines


def collect_transcripts(exclude_id: str | None) -> list[str]:
    lines: list[str] = []
    if not BRAIN_DIR.is_dir():
        return lines
    cutoff = time.time() - LOOKBACK_SECONDS
    files: list[tuple[float, Path]] = []
    for conv_dir in BRAIN_DIR.iterdir():
        if exclude_id and conv_dir.name == exclude_id:
            continue
        tpath = conv_dir / ".system_generated" / "logs" / "transcript.jsonl"
        try:
            st = tpath.stat()
        except OSError:
            continue
        if st.st_mtime >= cutoff and st.st_size > 0:
            files.append((st.st_mtime, tpath))
    files.sort(reverse=True)

    kept = 0
    for _, tpath in files:
        if kept >= 5 or time_left() <= 1.0:
            break
        conv_id = tpath.parent.parent.parent.name[:8]
        user_msgs: list[str] = []
        last_reply = ""
        try:
            with tpath.open("r", encoding="utf-8", errors="replace") as f:
                for raw in f:
                    if time_left() <= 0.8:
                        break
                    try:
                        obj = json.loads(raw)
                    except json.JSONDecodeError:
                        continue
                    kind = obj.get("type")
                    content = obj.get("content")
                    if not isinstance(content, str) or not content.strip():
                        continue
                    if kind == "USER_INPUT":
                        c = clean_text(content, limit=180)
                        if c and not c.startswith("/humour"):
                            user_msgs.append(c)
                    elif kind == "PLANNER_RESPONSE":
                        c = clean_text(content, limit=260)
                        if c:
                            last_reply = c
        except OSError:
            continue
        if not user_msgs:
            continue
        kept += 1
        lines.append(f"[chat {conv_id}]")
        # Keep first and up to last 3 user prompts to capture both goal and closing friction
        sampled = user_msgs[:1] + user_msgs[-3:] if len(user_msgs) > 4 else user_msgs
        seen: set[str] = set()
        for msg in sampled:
            if msg not in seen:
                seen.add(msg)
                lines.append(f"  U: {msg}")
        if last_reply:
            lines.append(f"  A(end): {last_reply}")
    return lines


def main() -> int:
    parser = argparse.ArgumentParser(description="Gather today's traces for /humour.")
    parser.add_argument("--exclude", default=None, help="Conversation ID to skip")
    args = parser.parse_args()

    started = time.monotonic()
    sections: list[str] = []

    transcripts = collect_transcripts(args.exclude)
    if transcripts:
        sections.append("## Today's Chats\n" + "\n".join(transcripts))

    git_lines = collect_git()
    if git_lines:
        sections.append("## Today's Git Activity\n" + "\n".join(git_lines))

    note_lines = collect_knowledge_notes()
    if note_lines:
        sections.append("## Recently Updated Knowledge Notes\n" + "\n".join(note_lines))

    elapsed = time.monotonic() - started
    header = f"# Day Digest ({elapsed:.2f}s)\n\n"
    body = "\n\n".join(sections) if sections else "(No recent activity found in the last 24 hours.)"
    output = header + body

    raw = output.encode("utf-8")
    if len(raw) > MAX_OUTPUT_BYTES:
        output = raw[: MAX_OUTPUT_BYTES - 40].decode("utf-8", errors="ignore").rstrip() + "\n… [truncated to stay concise]"

    sys.stdout.write(output + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
