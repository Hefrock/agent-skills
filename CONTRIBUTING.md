# Contributing a new skill

This repo follows the open [Agent Skills standard](https://agentskills.io) — every skill is a self-contained folder with a `SKILL.md` file, kept flat under `skills/` (no category subfolders). The one exception is a **section**: a folder under `skills/` with a `README.md` and no `SKILL.md`, holding a small group of skills that hand work to each other (today only `skills/executive-office/`). Add a section only when its skills share a handoff contract, not to categorize. CI discovers skills one level inside a section; register them in `marketplace.json` with their full path, e.g. `"./executive-office/c-suite-panel"`, and point agent files at `${CLAUDE_PLUGIN_ROOT}/executive-office/<skill>/...`. Categorization lives in this README and in `.claude-plugin/marketplace.json`, not in the directory tree.

## Steps

1. **Copy the template.**
   ```bash
   cp -r skill-template skills/your-skill-name
   ```
2. **Write `SKILL.md`.**
   - `name` should match the folder name exactly.
   - `description` is the most important field — it's what Claude reads to decide whether to load the skill. Be specific about trigger conditions, not just what the skill does.
   - Keep the body under ~500 lines. If it needs to be longer, move detail into a `references/` subfolder and load it on demand instead of dumping everything into the trigger-time file.
3. **Add only the subfolders you need** (`scripts/`, `references/`, `assets/`) — don't scaffold empty ones.
4. **Register it for Claude Code installs.** Add an entry to `.claude-plugin/marketplace.json`:
   - To make it independently installable, add a new object to `plugins`.
   - To bundle it with an existing plugin instead, add its path to that plugin's `skills` array.
5. **Adding custom subagents alongside a skill (optional).** If the skill needs a dedicated `.claude/agents`-style subagent (e.g. for context isolation a skill's own instructions can't enforce on their own), add an `agents/*.md` folder next to the skill and register it in `marketplace.json` too — but two things are easy to get wrong here:
   - The `agents` field only accepts a list of individual `.md` file paths. It does **not** accept a directory, unlike `skills`.
   - Every plugin entry in this repo's `marketplace.json` sets `"source": "./skills"`, which makes the shared top-level `skills/` folder each plugin's *root* for path resolution — that's why `"skills": ["./your-skill-name"]` is written relative to `./skills`, not to the skill's own folder. `agents` paths follow the same rule: `"agents": ["./your-skill-name/agents/some-agent.md"]`, listed explicitly, one per file.
   - **Inside an agent's `.md` body, never hardcode a path like `skills/your-skill-name/references/foo.md`.** That only resolves when Claude Code is running directly inside this cloned repo — it breaks for anyone who actually installs the plugin, since an installed plugin doesn't live at a stable `skills/your-skill-name/...` path relative to any working directory. Use a substituted path instead, and note that the two variables point at different places:
     - In a `SKILL.md`, write `${CLAUDE_SKILL_DIR}/references/foo.md` (or `/scripts/...`, `/assets/...`). It resolves to that skill's own folder.
     - In an `agents/*.md` file, write `${CLAUDE_PLUGIN_ROOT}/your-skill-name/references/foo.md`. `${CLAUDE_SKILL_DIR}` is not substituted in agent content, and because of the `"source": "./skills"` rule above, `${CLAUDE_PLUGIN_ROOT}` is the shared `skills/` folder — so the skill's folder name must be part of the path.
     - `${CLAUDE_PLUGIN_ROOT}/references/foo.md` with no skill name is always wrong here: on an installed copy it points at `skills/references/foo.md`, which does not exist. Ten skills and all six `fiction-workshop` agents shipped that form (confirmed against a real install cache) before it was caught. CI now checks that every such reference resolves to a real file.
6. **Add a row to the table in `README.md`.**
7. **Test it** by pointing Claude Code or claude.ai at the folder and confirming it triggers on the example prompts you wrote.

## Editing an existing skill's content

Bump `metadata.version` in `.claude-plugin/marketplace.json` whenever a PR
changes content inside an already-installed skill (`SKILL.md`, a `scripts/`
or `references/` file, `knowledge-os/constitution.md`, etc.) — not just when
adding a new skill. Claude Code gates content refresh on that version number:
an edit that ships without a bump sits invisibly on GitHub while every
existing install keeps serving the old cached copy, `/plugin marketplace
update` included. This repo shipped a real governance-scope fix (Laws 6/7/8)
that sat live on `main` for two days without reaching an installed vault,
purely because this step was skipped — see `knowledge-os/sitrep.md`.

You do not need to tag by hand. The `Release tag` workflow
(`.github/workflows/release-tag.yml`) tags the merge commit `vX.Y.Z` once CI has
succeeded on `main` for that exact commit. It does nothing when the version was
not bumped, skips a commit that is not on `main`, and fails loudly if the
version is not `X.Y.Z` or is lower than an existing tag (usually two PRs that
bumped to the same number — rebase and pick the next one). To preview or to tag
a specific commit, run it from the Actions tab (`dry_run` is on by default; pass a
full 40-character `sha` to target a commit). Without a tag, nothing durably
records which commit shipped which marketplace version — `v0.20.0` itself
was retroactively tagged for this reason once the gap was noticed.

Two limits to know: GitHub keeps only one queued run per concurrency group, so
a burst of merges can skip tagging a middle version (dispatch it by hand if so),
and the job's own tag pushes do not trigger other workflows.

## Keep it portable

- Don't assume Claude Code-only mechanics in the instructions unless the skill is genuinely Claude-specific. The plain `SKILL.md` + `scripts/`/`references/`/`assets/` structure works unmodified across every platform that supports the standard (Codex, Gemini CLI, Cursor, GitHub Copilot, and others).
- Write paths to a skill's own files as `${CLAUDE_SKILL_DIR}/scripts/...` (and a sibling skill's as `${CLAUDE_SKILL_DIR}/../<skill>/...`), never bare `scripts/...`, `../<skill>/...` or `skills/<skill>/...`; CI rejects the bare forms. Claude Code substitutes the variable; other platforms read it as "this skill's folder", which the README's install section says. It is the one Claude Code convention every skill here carries.
- Everything under `.claude-plugin/` is additive, Claude Code-only tooling. A skill must still work correctly with that folder deleted entirely.
- **Exception: skills using the `agents/*.md` convention from step 5 above.** Their core instructions depend directly on Claude Code's subagent mechanism, not just on additive `.claude-plugin/` registration — the "still works with `.claude-plugin/` deleted" guarantee does not hold for them, since the dependency lives in `skills/<name>/agents/`, outside that folder. State this plainly in the skill's own `SKILL.md` (a `## What's NOT built here` line is enough — see `fiction-workshop` for the pattern) rather than leaving a platform-specific hard dependency undocumented.
