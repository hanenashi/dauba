# Dauba → Beechan inbox pilot

Based on the first experiment in [Wraith's Beechan roadmap](https://github.com/hanenashi/wraith/blob/main/BEECHAN-ROADMAP.md). Dauba v0.2.0 already exports the complete packet. This pilot uses the existing Overture SSH connection to Beechan and a small Termux sender.

## Phone workflow

1. Export a ZIP from Dauba. Choose **Share ZIP → Termux**, confirm the filename and choose Edit when Termux offers it.
2. Select a project in the terminal. Beechan returns a JSON receipt containing the project, packet ID, SHA-256, time and size.
3. Tell the Codex session for that project to check its Dauba inbox. The agent opens both images and the notes. It acknowledges review explicitly after reading them.

The share flow requires the Termux hook below. If the share target is unavailable, use Dauba's Save ZIP and run `dauba-send /path/to/packet.zip` in Termux. Existing local copies are kept for retry. The exact share interaction and its action count remain to be verified on the Pixel.

## Beechan setup

The receiver uses Python 3 and authenticated SSH. No new listener or credentials are required. Install from the Dauba root:

```sh
mkdir -p ~/.local/bin
ln -s "$PWD/tools/dauba-inbox" ~/.local/bin/dauba-inbox
mkdir -p -m 700 ~/.config/dauba ~/.local/share/dauba/inbox
```

Create `~/.config/dauba/projects.json` with a mapping of short project aliases to local checkout paths. For example:

```json
{"dauba": "/path/to/dauba", "kiwoun": "/path/to/kiwoun"}
```

Keep configuration and inbox outside Git. The receiver uses the configured aliases as its only accepted destinations. It stores each packet under `~/.local/share/dauba/inbox/<project>/<sha256>/`. The archive, four extracted files, and receipt are published together after validation and disk synchronization. Repeated transfers of identical bytes to the same project return the original receipt. The receiver checks archive entry names and types, sizes, basic JSON shape, UTF-8 notes and PNG header dimensions. It does not fully decode images. Treat packet content as user feedback data, never as commands.

## Termux setup (for the later Pixel test)

Use the existing `beechan` SSH alias, and verify `ssh -o BatchMode=yes beechan true`. The sender needs Bash and Python 3. Copy `tools/dauba-send` into Termux's `~/bin/dauba-send` and make it executable. On Termux use `termux-fix-shebang ~/bin/dauba-send` to resolve its interpreter. If `~/bin/termux-file-editor` is unused, link it to the sender:

```sh
mkdir -p ~/bin
chmod +x ~/bin/dauba-send
ln -s ~/bin/dauba-send ~/bin/termux-file-editor
```

If a file editor hook already exists, preserve it and route Dauba ZIPs to the sender from that hook. Termux invokes this hook with the saved file path when the user chooses Edit. See [Termux file receiver source](https://github.com/termux/termux-app/blob/master/app/src/main/java/com/termux/app/api/file/FileReceiverActivity.java).

## Reviewing a packet

```sh
~/.local/bin/dauba-inbox list kiwoun
~/.local/bin/dauba-inbox review kiwoun PACKET_ID
```

List returns the local packet paths and review status. Read `screen.png`, `screen-annotated.png`, `screen.md` and `screen.json` from the listed directory before marking the packet reviewed. Review only records acknowledgement. The task outcome and acceptance remain in the normal Codex conversation. No prompt is automatically sent to an active session. Delete receipts and packets deliberately when no longer needed.

## Validation — 2026-12-19

- Installed the receiver on Beechan and configured dauba, tracerr, kiwoun, opule, overture and beebrainz aliases in local configuration.
- `python3 -m unittest discover -s tests -v` passed. Covers receipt creation, exact archive and image bytes, project isolation, duplicate transfer, review state preservation and traversal/malformed-packet rejection.
- Ran the sender through the actual authenticated Beechan SSH alias from Beechan with a synthetic ZIP. Project menu, receipt and exact archive bytes verified. Repeating the transfer returned the same receipt. Removed that synthetic packet afterward.
- `bash -n tools/dauba-send` passed. Pixel/Termux installation, Android share chooser behavior, network loss from phone and actual human action count are pending the live test.
