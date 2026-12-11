# 06-security (SEC)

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
