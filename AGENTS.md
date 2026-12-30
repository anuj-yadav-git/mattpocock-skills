## Agent skills

### Issue tracker

Issues and specs live as GitHub issues in `anuj-yadav-git/mattpocock-skills`. See `docs/agents/issue-tracker.md`.

### Triage labels

Default triage labels: `needs-triage`, `needs-info`, `ready-for-agent`, `ready-for-human`, `wontfix`. See `docs/agents/triage-labels.md`.

### Domain docs

Single-context layout: `GLOSSARY.md` + `docs/adr/` at the repo root. See `docs/agents/domain.md`.

### Runtime data files

`config.json` and `manual_shares.json` live in `reelbot/` (the package project root, next to `pyproject.toml`); they are gitignored.

### Shell quirks (this machine)

The shell is PowerShell: `tail` is not available (use `Select-Object -Last N`), `&&` is not a separator (use `;`), and the GitHub CLI must be invoked as `& "C:\Program Files\GitHub CLI\gh.exe" ...`.

### Ticket workflow

When a ticket's work is finished, run the code review (`/code-review`) over the changes since the last commit. Python source lines must not exceed 100 characters (enforced by `reelbot/tests/test_style.py`).
