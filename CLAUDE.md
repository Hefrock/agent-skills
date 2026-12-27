# agent-skills: notes for Claude Code

Portable agent skills (open SKILL.md standard), a Claude Code plugin marketplace, and two MCP servers. `README.md` and `CONTRIBUTING.md` are the full reference; this file holds what you can't see from the code.

## Before you change anything

- **Branch first.** Never commit to `main`. Ask before pushing or opening a PR. The repository ruleset also blocks direct pushes to `main`: a PR needs one approval and four passing checks (the repo admin can bypass for PRs).
- **Bump `metadata.version` in `.claude-plugin/marketplace.json`** on any PR that changes an installed skill's content (`SKILL.md`, `scripts/`, `references/`, agents). Without a bump, installed copies keep serving the old version. CI tags the release from the bump.
- **Layout:** skills live flat under `skills/<name>/`. Categories are README headings and `marketplace.json` fields, not folders. The one exception is `skills/executive-office/`, a real folder with a `README.md` and no `SKILL.md`, because its skills hand work to each other. Register its skills with their full path, e.g. `./executive-office/c-suite-panel`. Register every skill in `marketplace.json`.

## Paths inside skills (CI rejects the bare forms)

- In a `SKILL.md`: `${CLAUDE_SKILL_DIR}/references/foo.md`, never `references/foo.md` or `skills/<name>/...`.
- In `agents/*.md`: `${CLAUDE_PLUGIN_ROOT}/<skill-folder>/references/foo.md`. `${CLAUDE_PLUGIN_ROOT}` is the shared `skills/` folder, so the skill's folder name is part of the path.
- Keep `SKILL.md` under about 500 lines; move detail to `references/`. The `description` field is what triggers the skill, so say when to use it. Keep it under 1024 characters.

## Commands

No Python is on PATH here; use `nix-shell`. Run these before opening a PR:

```
nix-shell -p 'python3.withPackages (p: [p.pyyaml])' --run "python3 .github/scripts/check_repo_metadata.py"   # frontmatter, paths, registration, test wiring (a few seconds)
cd mcp/obsidian-vault && npm ci && npm test      # same for mcp/evidence-pinning
```

Each skill's `scripts/test_*.py` runs as its own step in `.github/workflows/ci.yml`. A new test file must be added there, or the metadata guard fails.

## Don't

- **Don't edit `examples/` transcripts** (prompts, outputs, run records). They are committed eval evidence. Regenerate through the skill's harness, don't hand-edit.
- **Don't read or write the Obsidian vault with filesystem tools.** Use the `obsidian-vault` MCP tools only.
- **Don't claim a check passed because the job succeeded.** Read the output. Compare a skill's installed copy against its source before trusting a run.

## Working rules from past mistakes

- **Set the pass mark before you run an eval,** and say if you move it. Report the first blind number; list changes of mind separately.
- **Say how you know.** A search-result summary is not a page you opened; label which is which. Test that a source loads before planning a count around it.
- **Build on the second need, not the first.** If you build on the first, state the exception and what gates it.
- **A lesson logged twice with "nothing yet" gets fixed first.** Add a check or a checklist line, not another note. Then break it once on purpose to confirm a failure stops something.

## Conventions

- `findings-ledger.json` records `repo-pincer` findings; when you fix one, update its record in the same PR.
- A skill that depends on Claude Code subagents (`agents/*.md`) must say so under "What's NOT built here" in its `SKILL.md`.
- Commit messages: short subject, body says why. Skill changes that touch evals report the numbers honestly, including weak ones.
