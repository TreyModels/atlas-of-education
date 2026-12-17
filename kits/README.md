# Kits

A kit is a small zip that lets anyone (or their AI assistant) rerun one model and check its headline numbers. Kits are published at `public/kits/<slug>-<version>.zip`, each with a `.sha256` file.

## Build one

```bash
node scripts/build-kit.mjs kits/<slug>/manifest.json
```

`kits/<slug>/manifest.json`:

```json
{
  "slug": "example",
  "version": "v1",
  "sourceRepo": "atlas-of-education",
  "sourceCommit": "<full commit hash the files come from>",
  "files": [
    { "from": "kits/example/README.md", "to": "README.md" },
    { "from": "kits/example/AI_PROMPT.md", "to": "AI_PROMPT.md" },
    { "from": "kits/example/EXPECTED.json", "to": "EXPECTED.json" },
    { "from": "kits/example/verify.py", "to": "verify.py" },
    { "from": "kits/example/requirements.txt", "to": "requirements.txt" },
    { "from": "research/example/model.py", "to": "model.py" }
  ]
}
```

- `from` is a repo-relative or absolute path to one file. The list is an allowlist: no globs, no directories, no nested archives.
- `to` is the path inside the zip.
- Every kit needs these files at the zip root:
  - `README.md`
  - `AI_PROMPT.md`, filled in from `AI_PROMPT.template.md`
  - `EXPECTED.json`, valid JSON
  - `verify.py`
  - `requirements.txt`, with every package pinned with `==`
- Every kit also needs a smoke configuration that runs in under 60 seconds.

## What the builder guarantees

- **No overwrites.** If `public/kits/<slug>-<version>.zip` or its `.sha256` already exists, the build stops. A cited kit is never replaced; bump the version instead.
- **Privacy scan.** Every file and every name is scanned before zipping. The build fails and lists each violation. The generic patterns are:
  - home-directory paths (`/Users/`, `/root/`)
  - email addresses other than `noreply` ones
  - `sk-` API keys
  - Word files with tracked changes or comments
  - `.DS_Store` files and `.git/` paths
  - nested archives
- **Local private terms.** Private terms are read at build time from the git-ignored file `_inputs/scan-terms.txt` (one per line). That list is never committed. Without the file, for example in CI, only the generic patterns run.
- **Reproducible zip.** Entries are sorted, all mtimes are set to 2026-01-01T00:00:00Z, file modes are 644, and there are no directory entries or extra attributes (`zip -X -D`). Building the same manifest twice gives the same SHA-256.
- **Provenance.** The builder adds a `KIT_MANIFEST.json` with the source repo, the commit and a SHA-256 for every file.
- **Size limit.** The build fails if the zip is over 10 MB.

## The AI prompt

`AI_PROMPT.template.md` holds the shared prompt. Copy it to `kits/<slug>/AI_PROMPT.md` and fill in `{{TITLE}}`, `{{SMOKE}}` (the smoke command) and `{{EXPECTED}}` (the numbers `verify.py` checks, in plain words). Keep the core instruction unchanged:

> Run `python verify.py` and paste its raw output. Do not summarize or claim a result you did not run.
