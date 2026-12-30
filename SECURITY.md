# Security Policy

## Supported Versions

| Version | Supported |
| --- | --- |
| `0.1.x` | Yes |

## Reporting a Vulnerability

Do **not** report security vulnerabilities (such as path traversal flaws in `./bin/sogf`, symlink clobbering bypasses, or prompt-injection escalation vectors in core governance skills) in public GitHub issues.

Please report vulnerabilities privately via [GitHub Security Advisories](https://github.com/AllenDEricDAlexander/SOGF/security/advisories/new).

Include in your report:

1. Affected component (`bin/sogf` subcommand, specific `SKILL.md`, or `agents/*` role definition).
2. Minimal reproduction steps or sample JSON input (`work-order.json` / `handoff.json`).
3. Expected behavior versus actual security impact.

You can expect an initial acknowledgment within **72 hours** and a remediation plan or status update within **7 days**.

## Security Boundaries and Scope

- **Architectural Governance vs. OS Sandbox**: SOGF enforces Segregation of Duties (`sogf-scout` and `sogf-checker` omit write tools in agent manifests, and `./bin/sogf verify-handoff` validates path globs and private-key headers), but OS-level syscall/network containment remains the responsibility of your host agent runtime (Antigravity, Claude Code, or Codex sandbox).
- **Two-Step Poka-Yoke Symlink Safety**: `./bin/sogf install` and `./bin/sogf uninstall` run in read-only preview mode unless `--confirm` is passed, and abort rather than overwriting pre-existing regular files or conflicting symlinks.
- **Out of Scope**: Vulnerabilities inside third-party LLM providers or host CLI runtimes unrelated to SOGF files and scripts.
