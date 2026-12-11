## Skill routing (from ~/ai-skills)

Two skill packs overlap here: Matt Pocock's and Superpowers. When both could fit a job, load one skill for it, not both:

| Job | Use | Not also |
|---|---|---|
| Stress-test a plan | `grill-me` | `brainstorming` |
| Turn a design into a plan | `writing-plans` | `to-spec` (unless I want it on the issue tracker) |
| Test-first coding | `tdd` | `test-driven-development` |
| Hard bug | `diagnosing-bugs` | `systematic-debugging` |
| Review a diff | `code-review` | `requesting-code-review` (that one is for handing work to a reviewer subagent) |

Superpowers skills sometimes say `superpowers:<name>`. Here they are installed without the prefix, so `superpowers:writing-plans` means the `writing-plans` skill.
