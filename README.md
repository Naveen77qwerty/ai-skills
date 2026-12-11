# ai-skills

My skills for coding agents, organised by purpose and installed into every agent from one place: Claude Code (CLI and desktop), T3 Code, Codex, Gemini CLI, OpenCode, Copilot CLI, Cline, Antigravity, Grok and Hermes.

```bash
./install.sh            # link everything (safe to re-run any time)
./manage status         # what's linked where
./manage list           # every skill + its one-line summary
./manage uninstall      # remove everything this repo added
```

Needs `python3` 3.11 or newer and nothing else. `scripts/sync.py` additionally needs `git` and `pyyaml`.

## How it works

```
skills/<category>/<skill-name>/SKILL.md     ← the actual skills, grouped for humans
global-rules/*.md                           ← always-on instructions, read before every task
catalog.toml                                ← where each skill came from, its summary, on/off
manage, install.sh                          ← links it all into the agents
scripts/sync.py                             ← re-pulls upstream skills, stamps the summaries
```

**Skills** load on demand. An agent only sees each skill's one-line description until the task (or you) calls for it. Every agent wants a flat `skills/<name>/` folder, so the installer symlinks each skill by name:

| Folder | Read by |
|---|---|
| `~/.claude/skills/` | Claude Code CLI, Claude desktop app (Code tab), T3 Code with the Claude provider |
| `~/.agents/skills/` | Codex, Gemini CLI, OpenCode, Copilot CLI, Cline, Cursor, Kimi, T3 Code with the Codex provider |
| `~/.gemini/config/skills/` | Antigravity (only if installed) |
| `~/.grok/skills/`, `~/.hermes/skills/` | Grok Build, Hermes (only if installed) |

Because these are symlinks, editing a skill here changes it in every agent at once. Copying the repo elsewhere? Run `./install.sh` again from the new place.

**Global rules** are always on. The installer stitches `global-rules/*.md` into each agent's own rules file, between `<!-- ai-skills:begin -->` and `<!-- ai-skills:end -->` markers. Anything else you've written in those files is left alone:
`~/.claude/CLAUDE.md`, `~/.codex/AGENTS.md`, `~/.gemini/GEMINI.md`, `~/.config/opencode/AGENTS.md`, `~/.copilot/copilot-instructions.md`.
Right now they hold the Karpathy guidelines plus a short routing table for the places where Matt Pocock's and Superpowers' skills overlap. Skip this part with `./install.sh --no-rules`.

**The `$` summaries.** In T3 Code, typing `$` shows each skill with a short summary. Codex reads it from `metadata.short-description`; Claude Code reads the first part of `description`. `sync.py` writes both from `catalog.toml`, starting with a category tag (`PLAN ·`, `BUILD ·`, `SEC ·` …) so the picker groups itself. You'll see the same text in Claude Code's `/` menu.

## Everyday use

- **Turn a skill off:** set `enabled = false` on it in `catalog.toml`, then run `./install.sh`. It's unlinked everywhere but stays in the repo.
- **Add your own skill:** create `skills/custom/<name>/SKILL.md`. The frontmatter `name:` must equal the folder name. Start the `description` with `MINE · <one-line summary>.`, then say when to use it. Run `./install.sh`. No catalog entry needed.
- **Update upstream skills:** `python3 scripts/sync.py --update` moves every source to its latest commit and records the new commit in `catalog.toml`. Run `git diff` to review what changed (read it; skills run with your agent's permissions), then `./install.sh`.
- **Move a skill to another category:** change its `category` in `catalog.toml`, run `python3 scripts/sync.py`, then `./install.sh`.
- **A skill of the same name already exists in an agent folder:** the installer skips it and tells you. `--force` moves the old one to `~/.local/state/ai-skills/backups/` and links ours.
- **Copies instead of symlinks:** `./install.sh --copy`, for an agent that won't follow links.
- **Claude-Code-only plugins** (things that need hooks or an MCP server, so they can't be plain `.md`): `./manage plugins` installs context-mode.

After installing, restart Claude Code and T3 Code so they rescan.

## Notes

- `code-review` (Matt Pocock) replaces Claude Code's built-in `/code-review` when installed globally. Disable it in the catalog if you prefer the built-in one.
- Superpowers' bootstrap (`using-superpowers`) is off. Without it, Superpowers skills are used on demand, like the rest, instead of taking over every conversation. Turn it on if you want the full Superpowers flow.
- T3 Code only shows skills for the Claude and Codex providers. With OpenCode-provider models in T3, skills don't load (a T3 limitation).
- Every installed skill costs roughly 100 tokens of context per session, for its description. In Claude Code, `/context` shows the real number. Turn off the ones you never use.
- Upstream licenses (MIT, Apache-2.0, CC-BY-SA-4.0) are kept inside each skill folder. Keep this repo private, or keep the license files if you publish it.

## Index

<!-- index:start -->
59 of 65 skills are installed (the rest are `enabled = false` in catalog.toml).

### [00-ground-rules](skills/00-ground-rules/) · RULES
How the agent should behave on every coding task.

| Skill | What it does | From | Installed |
|---|---|---|---|
| `$karpathy-guidelines` | Think first, keep it simple, make surgical changes, define done | karpathy | off |

### [01-plan-and-think](skills/01-plan-and-think/) · PLAN
Before code: interrogate the idea, write the spec, split the work.

| Skill | What it does | From | Installed |
|---|---|---|---|
| `$brainstorming` | Turn a rough idea into an agreed design before any code | superpowers | on |
| `$domain-modeling` | Keep the project glossary and design decisions (ADRs) up to date | mattpocock | on |
| `$grill-me` | Interview me hard about a plan until every decision is pinned down | mattpocock | on |
| `$grill-with-docs` | Grill a plan and write the glossary and ADRs as we go | mattpocock | on |
| `$grilling` | The interview engine behind grill-me; stress-tests any idea | mattpocock | on |
| `$prototype` | Build a throwaway prototype to answer a design question | mattpocock | on |
| `$to-questionnaire` | Turn an open decision into questions for a teammate/prof to answer | mattpocock | on |
| `$to-spec` | Turn this conversation into a spec on the issue tracker | mattpocock | on |
| `$to-tickets` | Split a plan or spec into tickets with blocking order | mattpocock | on |
| `$wayfinder` | Plan work too big for one session as a map of decision tickets | mattpocock | on |
| `$writing-plans` | Turn a spec into a step-by-step implementation plan | superpowers | on |

### [02-build](skills/02-build/) · BUILD
Writing the code: implementing plans, TDD, design, tooling.

| Skill | What it does | From | Installed |
|---|---|---|---|
| `$codebase-design` | Design deep modules: small interfaces, hidden complexity | mattpocock | on |
| `$dispatching-parallel-agents` | Run 2+ independent tasks at once in parallel subagents | superpowers | on |
| `$executing-plans` | Execute a written plan yourself, task by task, with checkpoints | superpowers | on |
| `$implement` | Build from a spec or tickets: TDD, then review, then commit | mattpocock | on |
| `$implement-spec` | Implement a whole spec with parallel subagents on one branch | mattpocock | on |
| `$improve-codebase-architecture` | Find refactor opportunities, HTML report, then grill the one you pick | mattpocock | on |
| `$modern-python` | Set up Python with uv, ruff and ty instead of pip/poetry | trailofbits | on |
| `$property-based-testing` | Property tests (Hypothesis, fast-check) that hunt edge cases | trailofbits | on |
| `$subagent-driven-development` | Execute a plan by giving each task to a fresh subagent + review | superpowers | on |
| `$tdd` | Red-green-refactor: failing test first, then the code | mattpocock | on |
| `$test-driven-development` | Strict test-first discipline: no code before a failing test | superpowers | on |
| `$using-git-worktrees` | Work in an isolated git worktree so your main checkout stays clean | superpowers | on |

### [03-debug](skills/03-debug/) · DEBUG
Something is broken or slow: find the root cause first.

| Skill | What it does | From | Installed |
|---|---|---|---|
| `$diagnosing-bugs` | Disciplined loop for hard bugs and slowdowns | mattpocock | on |
| `$systematic-debugging` | Find the root cause before proposing any fix | superpowers | on |

### [04-review-and-ship](skills/04-review-and-ship/) · SHIP
Reviewing, verifying, PRs, GitHub, merging.

| Skill | What it does | From | Installed |
|---|---|---|---|
| `$code-review` | Review a diff against repo standards and the spec (replaces Claude's built-in /code-review) | mattpocock | on |
| `$finishing-a-development-branch` | Wrap up a branch: tests, then merge, PR or discard | superpowers | on |
| `$gh-cli` | Use the logged-in gh CLI for anything GitHub | trailofbits | on |
| `$pr` | Write a clear pull request description | mattpocock | on |
| `$receiving-code-review` | Handle review feedback with rigor, not blind agreement | superpowers | on |
| `$requesting-code-review` | Have a reviewer subagent check the work before merging | superpowers | on |
| `$second-opinion` | Get an independent review of your changes from Codex | trailofbits | on |
| `$triage` | Sort GitHub issues and PRs into agent-ready briefs | mattpocock | on |
| `$verification-before-completion` | Run the checks and show the output before saying 'done' | superpowers | on |

### [05-frontend](skills/05-frontend/) · UI
Web UI design, accessibility, React/Next.js, browser testing.

| Skill | What it does | From | Installed |
|---|---|---|---|
| `$frontend-design` | Distinctive, deliberate UI instead of the generic AI look | anthropic | on |
| `$vercel-composition-patterns` | Fix boolean-prop sprawl with compound components | vercel | off |
| `$vercel-react-best-practices` | Performance rules for React and Next.js code | vercel | on |
| `$web-design-guidelines` | Audit UI code for accessibility and UX issues (file:line) | vercel | on |
| `$webapp-testing` | Test a local web app in a real browser with Playwright | anthropic | on |

### [06-security](skills/06-security/) · SEC
Trail of Bits audits: scanners, dependency risk, diff review.

| Skill | What it does | From | Installed |
|---|---|---|---|
| `$codeql` | Deep data-flow security scan with CodeQL (needs codeql) | trailofbits | on |
| `$differential-review` | Security review of a diff or PR, with blast radius | trailofbits | on |
| `$fp-check` | Verify a suspected bug: true or false positive, with evidence | trailofbits | on |
| `$sarif-parsing` | Read and summarise SARIF results from scanners | trailofbits | on |
| `$semgrep` | Run a Semgrep security scan (needs semgrep installed) | trailofbits | on |
| `$sharp-edges` | Spot footgun APIs and dangerous configs | trailofbits | on |
| `$supply-chain-risk-auditor` | Audit dependencies for advisories and abandoned packages | trailofbits | on |
| `$variant-analysis` | Found one bug? Hunt its siblings across the codebase | trailofbits | on |

### [07-learn-and-research](skills/07-learn-and-research/) · LEARN
Understanding things yourself: teaching, re-explaining, research.

| Skill | What it does | From | Installed |
|---|---|---|---|
| `$research` | Research a question from primary sources into a cited .md file | mattpocock | on |
| `$teach` | Teach me a concept step by step, in this codebase | mattpocock | on |
| `$wait-what` | That last answer didn't land: re-explain it simply | mattpocock | on |

### [08-session-and-tokens](skills/08-session-and-tokens/) · SESSION
Long sessions, handoffs, saving tokens.

| Skill | What it does | From | Installed |
|---|---|---|---|
| `$caveman` | Terse mode: answers only, far fewer tokens, until 'stop caveman' | caveman | on |
| `$caveman-commit` | Short Conventional Commits message, intent only | caveman | on |
| `$caveman-compress` | Compress CLAUDE.md/notes into caveman form to save input tokens | caveman | off |
| `$caveman-review` | One-line-per-finding code review (clashes with code-review triggers) | caveman | off |
| `$handoff` | Compress this session into a doc a fresh agent can continue from | mattpocock | on |
| `$retro` | Retro on a session: what to improve in your agent setup | mattpocock | on |

### [09-meta](skills/09-meta/) · META
Skills about skills: routers, setup, writing your own.

| Skill | What it does | From | Installed |
|---|---|---|---|
| `$ask-matt` | Not sure which flow to use? Routes you to the right Matt Pocock skill | mattpocock | on |
| `$diagnosing-superpowers` | Post-mortem when a Superpowers session went wrong | superpowers | off |
| `$setup-matt-pocock-skills` | Run once per repo before using Matt's engineering skills | mattpocock | on |
| `$skill-creator` | Create, improve and benchmark your own skills | anthropic | on |
| `$using-superpowers` | Superpowers bootstrap: check skills before EVERY reply (heavy, off) | superpowers | off |
| `$wizard` | Generate a bash wizard for setup steps only a human can do | mattpocock | on |
| `$writing-for-agents` | How to write good skills and AGENTS.md / CLAUDE.md files | mattpocock | on |
| `$writing-skills` | Write and pressure-test new skills, TDD style | superpowers | on |

### [custom](skills/custom/) · MINE
Your own skills. Drop a folder with a SKILL.md here.

_Nothing here yet._
<!-- index:end -->
