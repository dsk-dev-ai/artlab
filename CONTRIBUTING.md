# Contributing to artlab

Thanks for wanting to help! `artlab` is a small, fun, zero-dependency ASCII art tool. More art, more polish — but always pure stdlib.

## Getting started

```bash
git clone https://github.com/dsk-dev-ai/artlab.git
cd artlab
python -m pytest
```

No third-party dependencies, no virtualenv required — pure Python stdlib.

## How to contribute

1. **Open an issue** first for any bug or feature so we can discuss the approach.
2. **Fork** the repo and create a branch: `git checkout -b feat/my-change`.
3. **Add or update tests** in `tests/` — every change should be covered.
4. **Run the tests**: `python -m pytest` (all must pass).
5. Commit with a clear, conventional message (e.g. `feat: ...`, `fix: ...`, `docs: ...`).
6. Open a **pull request** back to `main`.

## Guidelines

- **Zero new dependencies.** Prefer stdlib. If you must add one, start a discussion first.
- New ASCII art belongs in the bundled art library (`artlab/core.py`) and should be referenced by the CLI.
- Keep color output correct: it must auto-disable when piped (respect `isatty()`, `NO_COLOR`, `FORCE_COLOR`).
- Follow the existing code style in `artlab/`.

## Project structure

```
artlab/
  cli.py    # command-line entry point
  core.py   # bundled ASCII art, block-letter renderer, color helpers
tests/      # pytest suite
```

## Questions?

Open an issue tagged `question`, or reach out via [GitHub Discussions](https://github.com/dsk-dev-ai/artlab/discussions) if enabled.
