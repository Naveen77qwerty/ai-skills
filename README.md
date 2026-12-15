# ai-skills

My skills for coding agents, organised by purpose and installed into every agent from one place: Claude Code (CLI and desktop), T3 Code, Codex, Gemini CLI, OpenCode, Copilot CLI, Cline, Antigravity, Grok and Hermes.

```bash
./install.sh            # link everything (safe to re-run any time)
./manage status         # what's linked where
./manage list           # every skill + its one-line summary
./manage uninstall      # remove everything this repo added
```

Needs `python3` 3.9 or newer and nothing else. `scripts/sync.py` additionally needs `git` and `pyyaml`.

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
118 of 126 skills are installed (the rest are `enabled = false` in catalog.toml).

### [00-ground-rules](skills/00-ground-rules/) · RULES
How the agent should behave on every coding task.

| Skill | What it does | From | Installed |
|---|---|---|---|
| `$coding-standards` | House style for TypeScript, JavaScript, React and Node | everythingcc | on |
| `$karpathy-guidelines` | Think first, keep it simple, make surgical changes, define done | karpathy | off |
| `$ponytail` | Lazy senior dev mode: the smallest change that fully solves the task | ponytail | on |

### [01-plan-and-think](skills/01-plan-and-think/) · PLAN
Before code: interrogate the idea, write the spec, split the work.

| Skill | What it does | From | Installed |
|---|---|---|---|
| `$be-ambitious` | Aim higher: the goal beyond the goal, expert depth, other fields' methods | beambitious | on |
| `$brainstorming` | Turn a rough idea into an agreed design before any code | superpowers | on |
| `$domain-modeling` | Keep the project glossary and design decisions (ADRs) up to date | mattpocock | on |
| `$egm-brainstorm` | EGM step 1: half-baked idea into structured hypotheses | egm | on |
| `$egm-draft` | EGM step 2: draft the design doc section by section | egm | on |
| `$egm-lite` | The 5-step EGM protocol for small fixes and quick iterations | egm | on |
| `$grill-me` | Interview me hard about a plan until every decision is pinned down | mattpocock | on |
| `$grill-with-docs` | Grill a plan and write the glossary and ADRs as we go | mattpocock | on |
| `$grilling` | The interview engine behind grill-me; stress-tests any idea | mattpocock | on |
| `$prototype` | Build a throwaway prototype to answer a design question | mattpocock | on |
| `$speckit-baseline` | Reverse-engineer a spec out of code that already exists | speckit | on |
| `$speckit-clarify` | Find the holes in a spec by asking up to 5 targeted questions | speckit | on |
| `$speckit-constitution` | Write the project constitution: the principles every spec must obey | speckit | on |
| `$speckit-plan` | Turn a spec into plan.md with design artifacts | speckit | on |
| `$speckit-specify` | Turn a plain-language feature idea into a formal spec.md | speckit | on |
| `$speckit-tasks` | Break a plan into a dependency-ordered tasks.md | speckit | on |
| `$speckit-taskstoissues` | Push tasks.md onto GitHub as ordered issues | speckit | off |
| `$task-breakdown` | Group a session's turns into what you were actually trying to do | ccsetup | on |
| `$to-questionnaire` | Turn an open decision into questions for a teammate/prof to answer | mattpocock | on |
| `$to-spec` | Turn this conversation into a spec on the issue tracker | mattpocock | on |
| `$to-tickets` | Split a plan or spec into tickets with blocking order | mattpocock | on |
| `$wayfinder` | Plan work too big for one session as a map of decision tickets | mattpocock | on |
| `$writing-plans` | Turn a spec into a step-by-step implementation plan | superpowers | on |

### [02-build](skills/02-build/) · BUILD
Writing the code: implementing plans, TDD, design, tooling.

| Skill | What it does | From | Installed |
|---|---|---|---|
| `$backend-patterns` | API design, DB optimisation and server patterns for Node and Next | everythingcc | on |
| `$clickhouse-io` | ClickHouse query and analytics patterns | everythingcc | on |
| `$codebase-design` | Design deep modules: small interfaces, hidden complexity | mattpocock | on |
| `$dispatching-parallel-agents` | Run 2+ independent tasks at once in parallel subagents | superpowers | on |
| `$egm-bootstrap` | Write README.md files across a whole repo subtree | egm | on |
| `$executing-plans` | Execute a written plan yourself, task by task, with checkpoints | superpowers | on |
| `$implement` | Build from a spec or tickets: TDD, then review, then commit | mattpocock | on |
| `$implement-spec` | Implement a whole spec with parallel subagents on one branch | mattpocock | on |
| `$improve-codebase-architecture` | Find refactor opportunities, HTML report, then grill the one you pick | mattpocock | on |
| `$modern-python` | Set up Python with uv, ruff and ty instead of pip/poetry | trailofbits | on |
| `$property-based-testing` | Property tests (Hypothesis, fast-check) that hunt edge cases | trailofbits | on |
| `$speckit-converge` | Diff the codebase against the spec and queue whatever is still unbuilt | speckit | on |
| `$speckit-implement` | Execute every task in tasks.md in order | speckit | on |
| `$subagent-driven-development` | Execute a plan by giving each task to a fresh subagent + review | superpowers | on |
| `$tdd` | Red-green-refactor: failing test first, then the code | mattpocock | on |
| `$tdd-workflow` | Test-first with an 80%+ coverage bar across unit and integration | everythingcc | on |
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
| `$consult-codex` | Quick second opinion on a diff from OpenAI Codex | ccsetup | on |
| `$consult-zai` | Quick second opinion on a diff from z.ai GLM | ccsetup | on |
| `$egm-drift-report` | Report where the design docs and the code have drifted apart | egm | on |
| `$egm-resolve` | Take the reviewers' deficiency reports and apply the fixes | egm | on |
| `$egm-review` | Run the EGM Goldfish review protocol over a design doc | egm | on |
| `$egm-review-loop` | Automated antagonistic multi-agent review loop against the quality bar | egm | on |
| `$finishing-a-development-branch` | Wrap up a branch: tests, then merge, PR or discard | superpowers | on |
| `$gh-cli` | Use the logged-in gh CLI for anything GitHub | trailofbits | on |
| `$ponytail-audit` | Whole-repo audit: bugs, security, load, untested risk, what to delete | ponytail | on |
| `$ponytail-debt` | List every shortcut: comment as a debt ledger | ponytail | on |
| `$ponytail-review` | Review a change: right, safe, holds under load, every line needed | ponytail | on |
| `$pr` | Write a clear pull request description | mattpocock | on |
| `$receiving-code-review` | Handle review feedback with rigor, not blind agreement | superpowers | on |
| `$requesting-code-review` | Have a reviewer subagent check the work before merging | superpowers | on |
| `$second-opinion` | Get an independent review of your changes from Codex | trailofbits | on |
| `$speckit-analyze` | Check spec, plan and tasks against each other for drift | speckit | on |
| `$speckit-checklist` | Generate a per-feature review checklist | speckit | on |
| `$triage` | Sort GitHub issues and PRs into agent-ready briefs | mattpocock | on |
| `$verification-before-completion` | Run the checks and show the output before saying 'done' | superpowers | on |

### [05-frontend](skills/05-frontend/) · UI
Web UI design, accessibility, React/Next.js, browser testing.

| Skill | What it does | From | Installed |
|---|---|---|---|
| `$agent-browser` | Drive a real browser from the CLI: navigate, fill, click, screenshot | agentbrowser | on |
| `$ai-image-creator` | Generate, edit or analyse images via OpenRouter models | ccsetup | on |
| `$astryx` | Meta's agent-ready design system, driven by the astryx command | astryx | on |
| `$banner-design` | Banners for social, ads, hero sections and print | uiuxpromax | on |
| `$brand` | Brand voice, visual identity and messaging frameworks | uiuxpromax | on |
| `$design` | The big one: brand, tokens, UI styling and logo generation together | uiuxpromax | on |
| `$design-md` | Synthesise a semantic design system into DESIGN.md | stitch | on |
| `$design-system` | Three-layer design tokens: primitive, semantic, component | uiuxpromax | on |
| `$enhance-prompt` | Sharpen a vague UI idea into a precise design prompt | stitch | on |
| `$frontend-design` | Distinctive, deliberate UI instead of the generic AI look | anthropic | on |
| `$frontend-patterns` | React and Next patterns for state, performance and UI | everythingcc | on |
| `$react-vite-dashboard` | Build a React + Vite dashboard with TanStack Query and tokens | stitch | on |
| `$reanimate` | Clone any animation frame by frame, then prove the copy moves the same | reanimate | on |
| `$remotion` | Generate walkthrough videos with Remotion | stitch | on |
| `$shadcn-ui` | Find, install and customise shadcn/ui components | stitch | on |
| `$site-md` | Turn site requirements into a SITE.md project constitution | stitch | on |
| `$slides` | HTML presentations with Chart.js and design tokens | uiuxpromax | on |
| `$stitch-loop` | Iteratively build a site with a baton-passing agent loop | stitch | on |
| `$taste-design` | Anti-generic UI standards written into a DESIGN.md | stitch | on |
| `$ui-styling` | Build accessible UI with shadcn/ui, Radix and Tailwind | uiuxpromax | on |
| `$ui-ux-pro-max` | Design intelligence for web, mobile and desktop interfaces | uiuxpromax | on |
| `$unslop` | Turn vibecoded AI-looking UI into something with its own character | unslop | on |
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
| `$security-review` | Checks for auth, user input, secrets and payment code | everythingcc | off |
| `$semgrep` | Run a Semgrep security scan (needs semgrep installed) | trailofbits | on |
| `$sharp-edges` | Spot footgun APIs and dangerous configs | trailofbits | on |
| `$supply-chain-risk-auditor` | Audit dependencies for advisories and abandoned packages | trailofbits | on |
| `$variant-analysis` | Found one bug? Hunt its siblings across the codebase | trailofbits | on |

### [07-learn-and-research](skills/07-learn-and-research/) · LEARN
Understanding things yourself: teaching, re-explaining, research.

| Skill | What it does | From | Installed |
|---|---|---|---|
| `$agent-reach` | Read Reddit, X, YouTube, GitHub and more from one CLI | agentreach | on |
| `$claude-docs-consultant` | Look things up in the official Claude Code docs | ccsetup | on |
| `$continuous-learning` | Harvest reusable patterns out of past sessions into new skills | everythingcc | on |
| `$research` | Research a question from primary sources into a cited .md file | mattpocock | on |
| `$teach` | Teach me a concept step by step, in this codebase | mattpocock | on |
| `$wait-what` | That last answer didn't land: re-explain it simply | mattpocock | on |

### [08-session-and-tokens](skills/08-session-and-tokens/) · SESSION
Long sessions, handoffs, saving tokens.

| Skill | What it does | From | Installed |
|---|---|---|---|
| `$audit-session-metrics` | Audit a metrics export for where the tokens went to waste | ccsetup | on |
| `$caveman` | Terse mode: answers only, far fewer tokens, until 'stop caveman' | caveman | on |
| `$caveman-commit` | Short Conventional Commits message, intent only | caveman | on |
| `$caveman-compress` | Compress CLAUDE.md/notes into caveman form to save input tokens | caveman | off |
| `$caveman-review` | One-line-per-finding code review (clashes with code-review triggers) | caveman | off |
| `$handoff` | Compress this session into a doc a fresh agent can continue from | mattpocock | on |
| `$retro` | Retro on a session: what to improve in your agent setup | mattpocock | on |
| `$session-metrics` | Tally this session's token use and cost from the raw log | ccsetup | on |
| `$strategic-compact` | Compact at phase boundaries instead of whenever it fills up | everythingcc | on |

### [09-meta](skills/09-meta/) · META
Skills about skills: routers, setup, writing your own.

| Skill | What it does | From | Installed |
|---|---|---|---|
| `$ask-matt` | Not sure which flow to use? Routes you to the right Matt Pocock skill | mattpocock | on |
| `$diagnosing-superpowers` | Post-mortem when a Superpowers session went wrong | superpowers | off |
| `$ponytail-gain` | Show ponytail's measured savings in code, cost and speed | ponytail | on |
| `$ponytail-help` | Reference card for ponytail's levels and commands | ponytail | on |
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
