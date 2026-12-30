# Contributing to SOGF

Contributions that sharpen institutional governance, eliminate context bloat, or add deterministic `P1` checks are welcome.

## Prerequisites

- Git `>= 2.x`
- Python `>= 3.11` (uses standard library `tomllib` only; zero external `pip` packages)

## Ways to Contribute

- **P1 Deterministic Checks (`bin/sogf`)**: Encode mechanically verifiable governance rules in Python standard library code rather than verbose prompt prose.
- **Skills (`skills/<name>/SKILL.md`)**: Refine Coasean routing, Lean Poka-Yoke/Andon procedures, Three Lines of Defense rubrics, FinOps accounting, or SECI retrospectives.
- **Agent Charters (`agents/*.md` and `agents/codex/*.toml`)**: Maintain strict parity between Markdown and Codex TOML role definitions.

## Governance Invariants for Pull Requests

1. **Segregation of Duties (SoD) Preservation**: `sogf-scout` and `sogf-checker` must never be granted `write_file` or `edit_file` tools.
2. **Zero-Based Context Budget**: Root `AGENTS.md` must stay at or below `2,000` estimated tokens (`<= 8,000` bytes), and overall skill progressive disclosure ratio must remain `>= 0.70`.
3. **Agent Dual-Format Parity**: Any change to `agents/<role>.md` must be mirrored in `agents/codex/<role>.toml`.
4. **Bilingual Documentation Sync**: User-facing changes to flags, workflows, limits, or directory layout must update both [README.md](README.md) and [README.zh-CN.md](README.zh-CN.md) in the same Pull Request.

## Verification Checklist Before Submitting a PR

Run the exact CI verification suite from the repository root:

```sh
./bin/sogf lint
./bin/sogf context-budget --root .
python3 -m unittest discover -s tests -v
```

All three commands must exit with code `0`.

## Commit Style and License

- Use clear imperative commit subjects (for example, `feat(cli): add stub detection to verify-handoff` or `docs(readme): sync bilingual CLI flags`).
- By submitting a contribution, you agree that your work is licensed under the repository's [MIT License](LICENSE).
