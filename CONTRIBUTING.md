# Contributing

## Source of truth

The canonical portable skill and its supporting references live in:

`plugins/double-diamond/skills/double-diamond/`

The Claude Code plugin wraps that skill and ships native Claude Code agents. GitHub Copilot and Codex adapters live under `adapters/`.

## Specialist instructions

The role files in `plugins/double-diamond/skills/double-diamond/agents/` are the single source for specialist instructions. After changing one, run `python scripts/build_agents.py` to regenerate the Claude Code, GitHub Copilot, and Codex agents. Do not edit the generated files by hand; `scripts/validate.py` fails when they differ.

## Licensing of contributions

This project is licensed under the PolyForm Shield License 1.0.0, and the copyright holder also offers separate commercial licenses. By submitting a contribution (for example a pull request), you confirm that you have the right to submit it, and you grant Peter Miľovčík a perpetual, worldwide, non-exclusive, royalty-free, irrevocable license to use, modify, and distribute your contribution, and to sublicense it under the project's license and under other license terms, including commercial licenses. You keep the copyright in your contribution. If you cannot agree to this, please open an issue instead of a pull request.

## Changes

- Keep the Double Diamond phases and their iterative nature intact.
- Keep orchestration and phase ownership with one primary agent.
- Prefer capability-based, optional specialists over one agent per phase.
- Preserve the Shared Work Context and handoff contract.
- Do not claim that prompt-level instructions are security boundaries.
- Keep harness-specific syntax and tool identifiers inside the corresponding adapter.
- Do not add model-specific assumptions unless the target harness requires them.

## Versioning

When changing the skill or a distributable adapter:

1. Update `metadata.version` in `SKILL.md`.
2. Update the Claude plugin version in `plugins/double-diamond/.claude-plugin/plugin.json`.
3. Update the plugin entry version in `.claude-plugin/marketplace.json`.
4. Add a dated entry to `CHANGELOG.md`.
5. Run `python scripts/build_agents.py` if a role file changed.
6. Run `python scripts/validate.py` and the available native validators.
7. Publish a new immutable Git tag/release. Never move an existing release tag.

## Tests

The version is read from `SKILL.md`; the validator checks that the plugin manifest, marketplace entry, and changelog agree with it. If `LICENSE` changes, copy it to `plugins/double-diamond/` and the skill folder; the validator checks that the three copies are identical.

Behavioural test scenarios and recorded results are in `docs/evaluation-scenarios.md`.

Run:

```bash
python scripts/validate.py
bash -n scripts/install-agents.sh
```

When available, also run `gh skill publish --dry-run` and both Claude Code plugin validation commands documented in `PUBLISHING.md`.

Test installer scripts only in disposable target directories. Check that the scripts preserve unrelated files and refuse to overwrite an existing skill unless `--force` / `-Force` is specified.
