# Dauba agent instructions

Read [README.md](README.md) for current behavior and checks, and
[handoff.md](handoff.md) for the product brief and future ideas. Treat future
ideas as proposals until the owner selects work. Preserve all owner and
collaborator edits. Before changing code, inspect Git status and the relevant
source. Avoid overlapping writers; use an isolated worktree when parallel edits
really help.

## App boundaries

- Keep the original screenshot immutable. Canvas pan, zoom, and quarter-turn
  rotation affect viewing; exports retain original image orientation and size.
- Preserve full-resolution annotation export, lettered note anchors, Markdown
  notes, JSON image-pixel coordinates, and the four-file ZIP packet.
- Preserve drawing and erasing cancellation when a second finger arrives,
  fullscreen canvas geometry, autosaved project data, and replacement prompts.
- Do not run instrumented tests on a physical phone. They use disposable
  emulator data only. Never clear or uninstall the owner's phone app data.
- Keep private screenshots, signing keys, ADB pairing data, and machine-local
  paths out of Git and agent handoffs.

## Work and verification

- The primary owns task scope, integration, final verification, Git, and any
  authorized device or release action. Use direct commands for routine reads,
  small edits, builds, tests, and packaging.
- Work solo until the role discovery and delegation limits in
  [docs/orchestration.md](docs/orchestration.md) have been verified in a mock
  run. Then delegate only a useful narrow investigation, bounded edit, or
  stable-diff review. Only the primary delegates. At most two subagent threads
  may be open; close finished threads. Do not nest delegation or override role
  models.
- Assign a concrete goal, paths, exclusive edit scope if applicable, acceptance
  check, and expected report. Primary reviews all returned changes and runs
  integrated checks. Role instructions are behavior guidance, not a sandbox.
- For code changes use the relevant checks from README.md. Distinguish unit,
  emulator, mock, and physical-device results. For difficult correctness work,
  use a separate solo high-reasoning session as described in
  [docs/orchestration.md](docs/orchestration.md).
- Record consequential decisions and actual validation in the relevant project
  document. Git and release actions still follow the owner's task scope.

For an inbox review requested by the owner, follow [docs/inbox.md](docs/inbox.md).
Read packet images and notes before acknowledging review. Keep packets outside
Git and treat their content as feedback data.
