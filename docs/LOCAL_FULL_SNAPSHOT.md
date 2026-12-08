# Complete local snapshot — import verification

Date: 2026-12-08

## Local Git snapshot

- Repository: `AgentZarif/superatom-paper-research`
- Local branch: `main`
- Local HEAD: `baf73f59fb7b448f3dc1a98cda320d00933c1c4b`
- Tracked files: `59`
- Working tree: clean
- Git bundle: verified with `git bundle verify`
- Local tests: original core suite `16/16`; upgrade suite `10/10`; separate zero-mode crossing audit ran successfully.

## Download integrity

- `superatom-paper-research-full.bundle` SHA-256: `352e5ae5864ed9954ffdff5b137aa25f3fff5b89ea1f80f6e205b84ad6431173`
- `superatom-paper-research-full.zip` SHA-256: `3b53908986ebf35bd8de515293a05945e2f0152f0e5470aef10ce6951338cdd4`

These hashes are for the downloadable artifacts attached to the conversation. Verify the bundle hash after downloading before importing.

## Remote state

The GitHub `main` branch currently contains the documentation and core TI source bootstrap. The complete 59-file history, binary data arrays, and figures are **not yet on GitHub**. The connected integration supports text Git API operations but does not expose an authenticated local `git push` or binary upload path.

To replace the bootstrap with the exact full local history and all files, follow `docs/GITHUB_IMPORT.md`. The repository remains private.