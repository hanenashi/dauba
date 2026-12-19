# Dauba Codex workflow

Adapted from [Tokebako](https://github.com/hanenashi/tokebako/blob/main/knowhow.md).
This is a repository development workflow. The Android app does not run agents.

## Normal work

Start from the trusted Dauba root with `codex --strict-config`. One primary
agent on GPT-5.6 Luna at low reasoning does routine work directly. The three
roles are installed for later use: `dauba_explorer` for read-only research,
`dauba_worker` for an exclusive bounded edit, and `dauba_reviewer` for a
stable-diff review. **Work solo until their runtime discovery and the
delegation limits are verified.** Once verified, the primary integrates and
checks all delegated work. Keep no more than two subagent threads open, with
no nested delegation. The cap is per CLI session. Close completed threads to
free slots.

For a difficult image, gesture, persistence, or concurrency problem, hand off
the exact problem and acceptance checks to a separate solo session:

```sh
codex --strict-config -m gpt-6.2-astra -c 'model_reasoning_effort="high"' -c agents.enabled=false
```

The owner and ChatGPT can brainstorm and review via Git and short project
documents. Codex CLI or app sessions are separate collaborators; they do not
share a live conversation. Before editing, inspect branch, status, current
revision, and incoming changes. Use one active writer per overlapping scope.
Do not reset or force-push over another collaborator's work.

Dauba exports `screen.png`, `screen-annotated.png`, `screen.md`, and
`screen.json`. When implementing a requested UI change from a packet, inspect
both images and the notes, identify the target repository, and keep private
packets out of Git by default. The proposed `.dauba.json` manifest and direct
repository loop in handoff.md are future ideas, not implemented app features.

## Validation record — 2026-12-19

- Source: Tokebako's historical preset, adapted to Dauba. Installed Codex CLI
  is 0.174.0. Its catalog lists GPT-5.6 Luna with low reasoning and GPT-6.2
  Astra with high reasoning.
- The repository was clean at `bfd3ceb` on `main`, aligned with `origin/main`,
  before this setup. Only orchestration files are part of this change.
- Added explicit trusted Dauba root in Beechan's user-local Codex config;
  the trusted `/home/beechan/GIT` parent alone did not load project settings.
  Trust stays outside Git. App-server `config/read` confirmed Dauba's project
  layer loads with Luna/low, agents enabled, two open threads, max depth one,
  and the V2 feature flag off. The installed catalog marks Luna V1 and Astra
  V2.
- `codex app-server --strict-config --print-startup-config` passed. A loopback
  mock Responses API with a disposable trusted Codex home produced successful
  `codex exec --strict-config --ephemeral` turns: the normal request sent
  `gpt-5.6-luna` at `low`, and the solo override sent `gpt-6.2-astra` at
  `high`. No live provider request or paid model call was made.
- Role discovery, a third-spawn rejection, nested-spawn rejection, slot reuse,
  and a disabled-agent spawn attempt were **not tested**. The simple mock
  returned final messages without tool calls; it did not exercise the agent
  runtime. Use the solo workflow until a scripted mock checks these cases.
  Recheck after CLI, catalog, or model changes. Mock results do not prove live
  provider availability, model quality, or behavior in Codex app sessions.

Use an emulator with disposable data for instrumented tests; the owner's
Pixel may contain the only copy of an unfinished project. For orchestration-
only edits, Android builds and tests provide no relevant signal.
