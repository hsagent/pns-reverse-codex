# PNS MiniGamer — continuation instructions

Read `START_HERE_RU.md` and `work/pns-minigamer-decompile/notes/TRANSFER_STATE.md`
before continuing. The parent repository's RULES.md remains applicable.

- Work on `reconstructed`; run its tests from that directory.
- The level goal supplied by the user is **600 points**.
- Last independently confirmed full checkpoint is 310. A later `88 -> 18`
  placement WAS sent once; its full server verification failed. Never repeat
  that placement or use the old 310 board as the current board.
- Recover a fresh full checkpoint before any further game input. Preserve
  the failed audits and distinguish expected output from server evidence.
- Game control on another machine requires checking its ADB serial, package,
  resolution, actual field, queue and target ownership. The previous machine's
  absolute paths, process IDs, sockets and coordinates are historical facts.
- Use only ordinary authorized game UI actions and exact-flow passive capture.
  Do not run or instrument the original EXE, send custom protocol requests,
  purchase boosters, restart the challenge or change account/network settings.
- Keep `solver_ready=False` until the remaining scheduler/config gaps are closed.
- Local configuration belongs in ignored `machine.local.json`; never commit
  credentials, client configuration, raw packet captures or session databases.

Changes already present in the source working tree are intentional. Do not
reset, clean or overwrite unrelated work. A portable export is a working-tree
snapshot, not a claim that all historical files were committed upstream.
