---
id: "b0d97ebd-c132-4af9-a2d1-aa68dd0e6b7d"
title: "Why Pendant / Code OSS opens and keeps editor tabs: settings diagnosis (Nov 2026)"
description: "Diagnosis of why files opened from Pendant chat (file links, changed-files summary, diff review) appear as permanent Markdown-preview tabs: no auto-open setting exists; cause is VS Code enablePreview:false plus a *.md preview association. Includes the one-line fix and the Pendant code paths checked."
status: "active"
created_at: "2026-11-06T04:10:10.607Z"
updated_at: "2026-11-06T04:10:10.607Z"
content_hash: "a6cbcb9dd9eaf2baf4be895f56a02fa5cee3feeaed51b66d10aa15435a3ecc4e"
source_paths:
  []
session_ids:
  - "3dbeb741-178f-41c9-a47a-d18b7a28333e"
memory_body_ids:
  []
---

# Editor tabs opening from Pendant chat — what actually causes it

Investigated in the `cdervis.vscode-pi` (Pendant) extension on Code OSS, after the user reported that
files opened during a turn "auto-open and stay open". The answer has two parts: the editor settling
and the extension.

## There is no auto-open switch in Pendant

All ~100 `pendant.*` settings were read (keys plus `markdownDescription`s). None of them opens,
suppresses, or closes an editor tab. The only code paths that create a tab are user actions:

| Trigger | Command used |
|---|---|
| File link in chat | resolves the path, then `vscode.open` / reveal; for a Markdown-looking path with **no line number** it calls `markdown.showPreview` (side variant when "open to the side") |
| "Open in editor" button on the changed-files summary or diff popover | `onOpenInEditor` handler |
| Click on a diff / file reference (`onOpenFile`) | `openFile` message |

Regex that decides "this is Markdown" in the link path: `/\.(md|markdown|mdown|mkdn|mkd|mdx)$/i`
(bundle symbol `yF`). Line-number suffixes are stripped with `/:\\d+(?:-\\d+)?$/` before that test.

Large-diff behaviour: `prepareWriteDiffReview` / `prepareEditDiffReview` only build an editor-tab diff
when `changedLineCount >= editDiffViewLineThreshold` / `writeDiffViewLineThreshold` (defaults 100) and
`allowExternalFileActions !== false`. Above the threshold the inline diff is replaced by a clickable
counts chip that calls `onViewEditDiff`.

## The real cause: two user settings

`~/.config/Code - OSS/User/settings.json` (lines 104–107):

```json
"workbench.editor.enablePreview": false,
"workbench.editorAssociations": {
    "*.md": "vscode.markdown.preview.editor"
},
```

- `enablePreview: false` — every editor opens as a **permanent** tab; nothing is reused or replaced.
  That is why tabs accumulate instead of being overwritten.
- The `*.md` association — those tabs render as **Markdown Preview**, which is the tab the user was
  seeing.

`~/code/automations/.vscode/settings.json` was checked and contains only worktree setup commands; it
overrides neither key. Pendant's own diff thresholds in the user settings are `10000`, i.e. far above
the default, so diffs never spill into an editor tab from that route.

## Fix offered (not applied at time of writing)

1. `"workbench.editor.enablePreview": true` — opens land in one reusable preview tab that gets
   replaced; Markdown previews included.
2. Optional: `"workbench.editorAssociations": {}` so `.md` opens as plain text (`Ctrl+Shift+V` for
   preview on demand). This does not affect Pendant's own `.md` links, which call
   `markdown.showPreview` directly.

The user was asked for approval before editing; his standing rule is "advise, then wait".

## Incidental locations confirmed while investigating

- Pendant logs: `~/.config/Code - OSS/User/globalStorage/cdervis.vscode-pi/` (per-turn
  `pendant-log-<timestamp>.txt`, `latest` symlink/dir).
- Changed-file summaries: `…/cdervis.vscode-pi/changed-file-summaries/<sha>.json`, one per session,
  with `runs[].groups[].entries[]` carrying `displayPath`, `added`, `removed`, `operations[].diff`.
- Editor/tab state lives in `<workspaceStorage>/<hash>/state.vscdb` (SQLite); the
  `memento/workbench.editors.files.textFileEditor` key holds per-file view state and is not the tab
  control the user was looking for.
