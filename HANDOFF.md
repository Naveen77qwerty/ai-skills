# HANDOFF: ai-skills setup (from a Claude chat, 2026-12-11)

Read this first if you're an agent picking this up. It covers everything that happened in the chat that built this repo, what was decided and why, what is verified versus assumed, and what's left to do.

---

## 1. Who and what

- **User:** Naveen, BTech CSE (3rd year). Linux desktop (hostname `renegader`, user `maverick`), Hyprland, dotfiles managed with GNU stow in `~/.dotfiles`. Prefers casual, direct, honest answers and pushes back when reasoning doesn't fit his situation.
- **Tools he uses:** Claude Code (CLI and the Claude desktop app's Code tab) and **T3 Code** (pingdotgg/t3code, a GUI that drives Claude Code, Codex, OpenCode and others). His home folder also has `.codex`, `.gemini`, `.opencode`, `.copilot`, `.cline`, `.grok`, `.hermes`, `.antigravity-ide`, `.agents`, `.t3`.
- **Goal:** a curated, honest set of agent skills (not only Anthropic's), organised into purpose folders, installed once and working across **all** his agents. Each skill shows a short summary when he types `$` in T3. Kept in a **private GitHub repo**.

---

## 2. Phase 1: research and recommendations

### What a skill is
A folder holding a `SKILL.md` (YAML frontmatter with `name` and `description`, then markdown instructions), following the open Agent Skills standard. An agent sees only name and description (roughly 100 tokens per skill) until a skill is triggered; then it loads the body. Anything that needs hooks or an MCP server is a **plugin**, not a plain skill.

### Recommended (and why)
| Pick | Source | Why it fits Naveen |
|---|---|---|
| Matt Pocock's skills (top pick) | mattpocock/skills (~329k stars) | Modular, you call what you need. `grill-me` before hackathons and capstone reviews, `handoff` for long sessions, `teach` so he learns rather than outsourcing (matters for placements), `diagnosing-bugs`, `tdd`. Run `/setup-matt-pocock-skills` once per repo. |
| Superpowers | obra/superpowers (~293k stars) | Full workflow: brainstorm, plan, subagents, TDD, review. Opinionated; overlaps heavily with Matt's. Advice given: start with Matt's, try Superpowers on a hackathon project. |
| Karpathy guidelines | forrestchang/andrej-karpathy-skills | 4 behavioural rules in one CLAUDE.md. Cheap. Stops the agent making changes nobody asked for. Adds friction on trivial edits. |
| Context Mode | mksglu/context-mode | Filters verbose shell output to save context. A plugin (MCP + hooks), Claude Code only. Heuristic, can clip output. |
| Vercel web-design-guidelines, react-best-practices | vercel-labs/agent-skills | Portfolio site and hackathon web apps. react-best-practices is tuned for Next.js App Router. |
| frontend-design, webapp-testing | anthropics/skills | Distinctive UI (portfolio); Playwright browser testing (slow and token-heavy, use at milestones). |
| Trail of Bits security | trailofbits/skills | For his MCP server / ERP pitch. Semgrep and CodeQL scans, dependency audit. Needs semgrep/codeql installed. |
| Caveman (optional) | JuliusBrussee/caveman | Cuts output tokens by about 65% via terse replies. |
| His own skill (best value) | to write | A `lab-eval-report` skill for his repeated 23CSE440 lab evals (UVa problems, rubric rows, report). **Offered, not built yet.** |

### Skipped (and why)
- **gstack, GSD:** overlap with Matt's/Superpowers. gstack reflects one founder's taste; GSD is overkill for small fixes.
- **Mega-packs (200+ skills):** too much description context.
- **Random registry skills:** a Snyk audit (Feb 2026) of 3,984 skills found 76 malicious payloads. Use known authors and read SKILL.md before installing.

### T3 Code compatibility
T3 drives the installed Claude Code (needs `claude auth login`), so Claude skills show up in T3 under the Claude provider. Skills also work under the Codex provider. **Skills do not load under T3's OpenCode-provider models** (a known T3 issue, closed "not planned").

---

## 3. Phase 2: what was built

### Location
`~/Documents/Repos/ai-skills` (a git repo, 2 commits on `main`; not pushed yet).

```
ai-skills/
├── README.md              how it works + generated index of every skill
├── HANDOFF.md             this file (untracked, commit it if you want)
├── catalog.toml           SOURCE OF TRUTH: upstream repos pinned to commits, every skill's
│                          category, $ summary, enabled on/off, global-rule sources
├── install.sh             wrapper for `./manage install`
├── manage                 python CLI: install | status | list | uninstall | plugins
├── scripts/sync.py        re-copies upstream skills at pinned commits (--update = latest),
│                          stamps summaries, rebuilds READMEs. Needs git + pyyaml.
├── global-rules/          always-on instructions, stitched into each agent's rules file
│   ├── 10-karpathy-guidelines.md   (copied from upstream CLAUDE.md)
│   └── 20-skill-routing.md         (which skill to use where Matt/Superpowers overlap)
└── skills/
    ├── 00-ground-rules/ 01-plan-and-think/ 02-build/ 03-debug/ 04-review-and-ship/
    ├── 05-frontend/ 06-security/ 07-learn-and-research/ 08-session-and-tokens/ 09-meta/
    ├── custom/            his own skills go here (no catalog entry needed)
    └── .managed.json      which folders sync.py owns (it never touches custom/)
```

### Key design decisions
1. **Category folders are for humans only.** Every agent needs a flat `<skills-dir>/<name>/SKILL.md`, so `manage install` symlinks each skill **by name** into each agent's folder. Edit a skill in the repo and it changes in every agent. `--copy` is available for agents that won't follow symlinks.
2. **Upstream skills are vendored (copied in), pinned to commits** in `catalog.toml`, with license files kept. `sync.py --update` bumps them; review `git diff` before re-installing.
3. **The `$` summary is stamped into each SKILL.md** by `sync.py`. Only frontmatter changes (3–4 lines per skill; the body stays byte-identical to upstream):
   - `description: "<TAG> · <summary>. <original description>"`. Claude Code and T3 (Claude provider) show `description`.
   - `metadata.short-description: "<TAG> · <summary>"`. Codex (and T3 via Codex) shows this.
   - Tags: RULES, PLAN, BUILD, DEBUG, SHIP, UI, SEC, LEARN, SESSION, META, MINE.
4. **Global rules ("read before every task")** are written between `<!-- ai-skills:begin -->` and `<!-- ai-skills:end -->` markers into whichever of these exist: `~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md`, `~/.gemini/GEMINI.md`, `~/.config/opencode/AGENTS.md`, `~/.copilot/copilot-instructions.md`. Existing content is preserved. Uninstall removes the block, and deletes the file if only our block was in it. `--no-rules` skips this. If those files are stowed symlinks into `~/.dotfiles`, the block lands in the dotfiles repo.
5. **Collisions are safe.** If a skill name already exists in an agent folder and isn't ours, it's skipped with a warning. `--force` moves it to `~/.local/state/ai-skills/backups/<timestamp>/` first. Disabled or removed skills get their links pruned on the next install. Manifest: `~/.local/state/ai-skills/manifest.json`.
6. **`manage` needs only python3 3.9+.** It uses `tomllib` when available and falls back to a built-in mini TOML parser (tested to give identical output). `sync.py` needs 3.11+ and pyyaml.

### Where agents look (install targets)
| Target key | Folder | Read by | How it's known |
|---|---|---|---|
| claude | `~/.claude/skills` (or `$CLAUDE_CONFIG_DIR/skills`) | Claude Code CLI, desktop Code tab, T3 (Claude provider) | Claude docs + T3 source (`apps/server/src/provider/Drivers/ClaudeSkills.ts` scans `<config>/skills/<entry>/SKILL.md`) |
| agents | `~/.agents/skills` | Codex, Gemini CLI, OpenCode, Copilot CLI, Cline, Cursor, Kimi, T3 (Codex provider) | vercel-labs/skills CLI source (`src/agents/definitions.ts`, "universal" agents read the canonical `~/.agents/skills`) |
| antigravity | `~/.gemini/config/skills` | Antigravity (IDE/CLI) | same source; Antigravity doesn't read `~/.agents/skills` globally |
| grok | `~/.grok/skills` | Grok Build | same source |
| hermes | `~/.hermes/skills` | Hermes Agent | same source |

Targets are auto-detected by whether the agent's folder exists; `--only claude,agents` overrides. `~/.agents/skills` already had **`hf-cli`** (his own); it's left untouched.

### Skills: 65 vendored, 59 enabled
**00-ground-rules:** `karpathy-guidelines` **(off, already always-on via global-rules)**
**01-plan-and-think:** grill-me, grilling, grill-with-docs, to-spec, to-tickets, wayfinder, to-questionnaire, prototype, domain-modeling (Matt); brainstorming, writing-plans (Superpowers)
**02-build:** implement, implement-spec, tdd, codebase-design, improve-codebase-architecture (Matt); executing-plans, subagent-driven-development, dispatching-parallel-agents, test-driven-development, using-git-worktrees (Superpowers); property-based-testing, modern-python (Trail of Bits)
**03-debug:** diagnosing-bugs (Matt), systematic-debugging (Superpowers)
**04-review-and-ship:** code-review, pr, triage (Matt); requesting-code-review, receiving-code-review, verification-before-completion, finishing-a-development-branch (Superpowers); gh-cli, second-opinion (ToB; second-opinion asks Codex to review your diff)
**05-frontend:** frontend-design, webapp-testing (Anthropic); web-design-guidelines, vercel-react-best-practices (Vercel); `vercel-composition-patterns` **(off)**
**06-security (ToB):** semgrep, codeql, sarif-parsing, supply-chain-risk-auditor, differential-review, sharp-edges, fp-check, variant-analysis
**07-learn-and-research (Matt):** teach, wait-what, research
**08-session-and-tokens:** handoff, retro (Matt); caveman, caveman-commit; `caveman-review` **(off, clashes with code-review triggers)**, `caveman-compress` **(off)**
**09-meta:** ask-matt, setup-matt-pocock-skills, wizard, writing-for-agents (Matt); writing-skills (Superpowers); skill-creator (Anthropic); `using-superpowers` **(off: its bootstrap would take over every conversation)**, `diagnosing-superpowers` **(off)**

The user said "install all"; the 6 that are off were judgement calls, explained to him, and easy to flip with `enabled = true` + `./install.sh`.

Upstream pins: mattpocock `5bcbaba`, superpowers `22f0b46`, karpathy `2c60614`, vercel `18e8440`, anthropic `c82f95b`, trailofbits `c8b8821`, caveman `c5fea1e`.

---

## 4. Testing done
- In a fake `$HOME` in the cloud sandbox: install, re-install (idempotent: "59 unchanged"), disabling a skill prunes its links, a custom skill in `skills/custom/` gets picked up, a clash is skipped and then replaced with `--force` (backup made), `--copy` and switching back to symlinks, `--dry-run`, uninstall (removes only our links; restores the pre-existing CLAUDE.md content; deletes rules files it created).
- All 65 SKILL.md frontmatters parse as YAML, and `name` equals the folder name everywhere (both required by Claude Code and T3). Longest description is 915 chars, under the 1024 limit.
- On his machine's desktop sandbox (Ubuntu 22.04 VM, Python 3.10): `git log` and `git fsck` are clean, `./manage list` works, and install into a fake home linked 59 skills.
- Bugs found and fixed along the way: nested `metadata:` blocks (Vercel, `pr`) are now preserved rather than flattened; uninstall used to leave empty rules files; `manage` failed on Python < 3.11 (fallback parser added).

## 5. Verified vs assumed
- **Verified from source code:** T3 reads `~/.claude/skills/*/SKILL.md` and follows symlinks for existence checks. T3 shows `shortDescription || description` on `$` chips. Codex/Gemini/OpenCode/Copilot/Cline read `~/.agents/skills` (per the vercel skills CLI's agent table).
- **Assumed, not verified on his real machine:**
  - Codex follows **symlinked** skill folders (if `$` in T3/Codex shows nothing, re-run `./install.sh --only agents --copy`).
  - `~/.copilot/copilot-instructions.md` is Copilot CLI's global rules path.
  - OpenCode may list skills twice, since it reads both `~/.claude/skills` and `~/.agents/skills` (same skill, so probably deduped).
- **The real install has NOT been run.** The bridge from the chat couldn't access `~/.claude` (protected), so Naveen runs it himself.

## 6. Notes and caveats
- Matt's `code-review` **overrides Claude Code's built-in `/code-review`** when installed as a personal skill. Disable it in the catalog if he prefers the built-in.
- Superpowers skills mention `superpowers:<name>`; here they're installed without the prefix (the global routing rule explains this to agents).
- About 59 descriptions means roughly 6k tokens of context per session. Check with `/context` in Claude Code and turn off unused ones.
- Trail of Bits scanner skills need `semgrep` / `codeql` installed to actually run.
- Context Mode isn't installed. `./manage plugins` runs `claude plugin marketplace add mksglu/context-mode` and `claude plugin install context-mode@context-mode` (Claude Code only).
- Both git commits have a **placeholder author** `Naveen <naveen@localhost>`.
- Licenses: MIT (Matt, Superpowers, Karpathy, Vercel, Caveman), Apache-2.0 per skill (Anthropic), CC-BY-SA-4.0 (Trail of Bits). Fine in a private repo; keep the license files if it ever goes public.

## 7. TODO (in order)
1. ~~Dry-run, install, status.~~ **Done 2026-12-11** — see section 9.
2. ~~Check summaries show up.~~ **Done** for Claude Code (verified in-session). Still to check by hand: `$` in T3 under the Codex provider.
3. ~~Delete the two tarballs.~~ **Done.**
4. ~~Fix the commit author.~~ **Done** — both commits are now `Naveen77qwerty <ssn597844@gmail.com>`, same tree (`cb00b01`), SHAs changed to `e1a6be2` / `82863f1`.
5. Push: `gh repo create ai-skills --private --source=. --push`. **Not done — waiting on the go-ahead.** (HANDOFF.md is committed.)
6. ~~`pip install pyyaml`.~~ Already there (pyyaml 6.0.4, Python 3.14.10, so `tomllib` is used too). `./manage plugins` for Context Mode: **not run**, still optional.
7. Build the first custom skill: `skills/custom/lab-eval-report/SKILL.md` (name must equal the folder name; description starts `MINE · <summary>.`), based on the 23CSE440 lab eval format (UVa problems, rubric rows, report). Then `./install.sh`. **Blocked:** needs a real past lab-eval doc or the rubric to copy from.
8. After a week of use, trim skills never touched (`enabled = false`) to cut context cost.

## 8. Cheat sheet
```bash
./install.sh [--dry-run] [--copy] [--no-rules] [--only claude,agents] [--force]
./manage status | list | uninstall | plugins
python3 scripts/sync.py            # re-copy at pinned commits + restamp summaries
python3 scripts/sync.py --update   # bump all sources to latest, then review git diff
python3 scripts/sync.py --index    # just rebuild README tables
```


---

## 9. Install record — 2026-12-11, on the real machine

Ran by an agent in T3 Code on `renegader`, Python 3.14.10.

**Installed:** `./install.sh --only claude,agents,antigravity,grok` → 59 symlinks each into
`~/.claude/skills`, `~/.agents/skills`, `~/.gemini/config/skills`, `~/.grok/skills`.
0 broken links in all four. Rules blocks written to all five files
(`~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md`, `~/.gemini/GEMINI.md`,
`~/.config/opencode/AGENTS.md`, `~/.copilot/copilot-instructions.md`) — none of them existed
before, so each is now ours alone and `./manage uninstall` will delete them outright.

**Deliberately skipped: `hermes`.** `~/.hermes/skills` is **not** a flat skills folder. It is
nested, `<category>/<name>/SKILL.md` (apple, autonomous-ai-agents, creative, devops, email,
media, note-taking, productivity, research, social-media, software-development, web), with its
own `.bundled_manifest` and `.curator_state`. The handoff's assumption that Hermes reads flat
`<skills>/<name>/SKILL.md` is wrong, or at least incomplete — nothing it ships sits at depth 1.
Also the "clash" on `research` the dry-run reported is a **category folder**, not a skill.
Dropping 59 flat folders in there would be clutter its curator may prune. If Hermes support is
wanted later, `manage` needs a per-target nested layout option (e.g. link into
`~/.hermes/skills/<our-category>/<name>`), not a `--only hermes`.

**`~/.gemini/config/skills` and `~/.grok/skills` did not exist** and were created by the
installer (it detects on the parent agent dir). The paths are still only as good as
vercel-labs' agent table — unverified against Antigravity and Grok Build themselves. If either
never lists the skills, that's the first thing to doubt; `./manage uninstall` cleans them up.

**Verified for real, not assumed:** this very Claude Code session listed the skills immediately
after install with the stamped descriptions (`PLAN · …`, `SEC · …`, `BUILD · …`), i.e. the
`description` stamping works and Claude Code follows the symlinks. Note the model-facing list
shows ~45, not 59: the ones with `disable-model-invocation: true` (grill-me, handoff, teach …)
are user-invoked only by design.

**Left alone:** `~/.claude/skills/hf-cli` (his own) and `~/.claude/skills/synced/` — the latter
is **T3 Code's own bucket-sync folder** (`.bucket-<uuid>` markers, UUID-named dirs; it is where
the `anthropic-skills:*` set comes from). `manage status` lists both under "not from this repo",
which is correct behaviour.

---

## 10. Second round — 2026-12-11, Naveen's own list

He named 14 things he'd saved and asked for all of them, categorised, best variant where several
existed, no merging. Result: **65 → 125 skills in the repo, 59 → 117 installed**, 12 new sources.

| He said | Picked | Skills | Note |
|---|---|---|---|
| the be-ambitious URL | robonuggets/be-ambitious | 1 | root-level SKILL.md, MIT |
| speckit | dceoy/speckit-agent-skills | 11 (1 off) | **AGPL-3.0** — see warning below |
| frontend-design | *already installed* (anthropic) | 0 | nothing to do |
| UI/UX pro max | nextlevelbuilder/ui-ux-pro-max-skill | 7 | `.claude/skills/`, not the `cli/assets/` mirror |
| stitch skills | google-labs-code/stitch-skills | 8 of 16 | see the `stitch::` problem below |
| astryx | meta/astryx | 1 | `plugins/astryx/skills/astryx` |
| agent browser | vercel-labs/agent-browser | 1 | `skills/agent-browser`; `skill-data/*` is CLI-internal, skipped |
| ponytail | DietrichGebert/ponytail | 6 | `skills/`, not the `.openclaw/` mirror |
| unslop | heydamir/unslop | 1 | **CC-BY-4.0**, attribution required |
| elephant goldfish | google/elephant-goldfish-model | 8 | skipped `openai/skills/egm-in-chat` (variant of egm-lite) |
| agent reach | Panniantong/Agent-Reach | 1 | source folder is `agent_reach/skill`, frontmatter name is `agent-reach` |
| claude code setup | centminmod/my-claude-code-setup | 7 | |
| everything claude code | WorldFlowAI/everything-claude-code | 8 of 11 | **no license**; 3 are broken, below |
| get shit done | — | **0** | not a skill pack, see below |

### Variants rejected (he said pick the best, don't merge)
- **unslop** is three unrelated projects with the same name. Took heydamir/unslop (29k★, UI).
  Left: theclaymethod/unslop (writing, **no license**), felipebasurto/unslop-ui (MIT, copy only).
- **ponytail**: took the canonical DietrichGebert repo over ponytail-lite and karpathy-ponytail-skills.
- **speckit**: github/spec-kit itself ships only 2 skills (`add-community-extension`, `code-review`
  — the latter would collide with Matt's). dceoy/speckit-agent-skills is the real skill-form port.
- **elephant-goldfish**: google's over vshvedov's (107★).
- Every repo with a mirrored skill tree (`.cursor/`, `.openclaw/`, `cli/assets/`) — took one copy.

### Four things that genuinely could not be done as asked
1. **get-shit-done has zero SKILL.md.** It is an npm package (`get-shit-done-cc` v1.50.0) with 68
   commands, ~40 subagent definitions, hooks and a CLI, installed by `npx get-shit-done-cc`. It
   cannot be a catalog entry. It also writes into `~/.claude/commands` and `~/.claude/agents`
   directly, outside this repo's management, and its `gsd-code-reviewer` would sit next to Matt's
   `code-review`. **Naveen's decision, asked and answered 2026-12-11: leave it out.** Reasons: the
   round-one research already declined GSD as overkill for small fixes, and he now has two
   spec-driven pipelines (speckit, egm) covering similar ground. Don't re-propose it; if he ever
   wants it, `npx get-shit-done-cc`, ideally inside one throwaway repo rather than globally.
2. **8 of stitch's 16 skills are named `stitch::<x>`** (plugin-namespaced: `stitch::generate-design`,
   `stitch::code-to-design`, `stitch::extract-design-md`, `stitch::extract-static-html`,
   `stitch::manage-design-system`, `stitch::upload-to-stitch`, `stitch::react-components`,
   `stitch::react-native`). `name` must equal the folder name, and `::` is not a valid skill name
   standalone — they only work installed as the upstream *plugin*. Took the 8 plain-named ones.
   Those 8 are also the MCP-dependent core, so the plugin route
   (`claude plugin marketplace add google-labs-code/stitch-skills`) + the Stitch MCP server is the
   only way to get them.
3. **3 of everything-claude-code's 11 skills have no YAML frontmatter at all** — `eval-harness`,
   `project-guidelines-example`, `verification-loop` start straight at `# Heading`. No name, no
   description, so no agent can load them. Took the other 8.
4. **Nothing from stitch works without the Stitch MCP server**, installed separately.

### Licence problems to know about
- **dceoy/speckit-agent-skills is AGPL-3.0.** Fine for private use. If this repo is ever made
  public, AGPL is viral and would reach the whole repo. Both facts are recorded in `catalog.toml`.
- **WorldFlowAI/everything-claude-code has no licence file**, and was last pushed 2026-01-23.
  No redistribution rights at all; private use only.
- heydamir/unslop is CC-BY-4.0 (attribution), stitch and egm are Apache-2.0, the rest MIT.

### Turned off on purpose (3 of 60)
- `speckit-taskstoissues` — upstream's own description says "Deprecated:".
- `security-review` (everything-claude-code) — the name collides with Claude Code's **built-in**
  `/security-review`; installing it silently overrides it, the same trap as Matt's `code-review`.
- (`vercel-composition-patterns`, `karpathy-guidelines`, `using-superpowers`,
  `diagnosing-superpowers`, `caveman-review`, `caveman-compress` stay off from round one.)

### The cost, measured
Enabled descriptions now total **36,106 characters ≈ 9,000 tokens of context per session**, up from
roughly 6k. Check with `/context`. Overlaps worth watching: `ponytail` vs the Karpathy global rule
(same job — simplicity and surgical changes); `tdd-workflow` vs `tdd` vs `test-driven-development`
(three now); `speckit-*` vs `egm-*` vs `to-spec`/`writing-plans` (three spec-driven pipelines);
`agent-browser` vs `webapp-testing`; `consult-codex` vs `second-opinion`. Generic new names to keep
an eye on for future collisions: `design`, `brand`, `slides`, `design-system`, `ui-styling`.
