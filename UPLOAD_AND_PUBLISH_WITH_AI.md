# Task brief: upload and publish this repository

Give this document and the extracted repository folder to Claude Code, GitHub Copilot, Codex, or another coding agent.

---

You are responsible for preparing and publishing this Double Diamond Agent package as a public GitHub repository.

## Goal

Publish the complete repository as:

- Repository: `PeterMilovcik/DoubleDiamond`
- Visibility: **public**
- Initial release: `v0.2.0`
- Agent Skill name: `double-diamond`

The GitHub owner (user or organization) must be the one explicitly provided by the developer. If it is not provided and cannot be unambiguously established from the developer's instruction, ask for it before creating or publishing the repository. Do not guess the owner.

## Your responsibilities

1. Inspect the extracted package and read `README.md` and `PUBLISHING.md`.
2. Preserve the existing Double Diamond methodology and its references. Do not rewrite or simplify the skill unless a validation problem requires a change.
3. Check for accidental secrets, credentials, personal information, temporary files, or unrelated files before publishing.
4. The licensing decision is confirmed: PolyForm Shield 1.0.0 plus a paid commercial license for competing products (`LICENSE`, `COMMERCIAL-LICENSE.md`), copyright holder Peter Miľovčík. Do not change it without the developer's explicit approval.
5. Run:
   - `python scripts/validate.py`
   - `bash -n scripts/install-agents.sh` (when Bash is available)
   - `gh skill publish --dry-run`
   - `claude plugin validate ./plugins/double-diamond --strict` and `claude plugin validate . --strict` when Claude Code CLI is available.
6. Fix validation failures. Do not claim a native harness validation passed if the relevant CLI is unavailable or the command was not run.
7. Check `gh auth status` and confirm the intended owner/repository. Do not expose credentials or tokens.
8. Create the public repository if it does not exist, or use the existing target repository if the developer provided one. Do not overwrite or force-push an existing repository's history.
9. Commit and push the repository contents to the default branch.
10. Run `gh skill publish --tag v0.2.0` from the repository root. If that tag already exists, do not move, overwrite, or delete it. Stop and ask the developer whether to publish a new version after updating all version metadata and the changelog.
11. Verify that the GitHub repository is public, the release exists, and `gh skill preview PeterMilovcik/DoubleDiamond double-diamond` can retrieve the published skill.
12. Report the repository URL, release URL, validation performed, any validation not available, and exact install commands.

## Installation commands to report

Portable skill:

```bash
gh skill install PeterMilovcik/DoubleDiamond double-diamond@v0.2.0 --agent github-copilot --scope project
gh skill install PeterMilovcik/DoubleDiamond double-diamond@v0.2.0 --agent claude-code --scope project
gh skill install PeterMilovcik/DoubleDiamond double-diamond@v0.2.0 --agent codex --scope project
```

Full Claude Code plugin:

```text
/plugin marketplace add PeterMilovcik/DoubleDiamond
/plugin install double-diamond@double-diamond-marketplace
```

Optional Copilot/Codex specialists are installed by cloning the repository and running `scripts/install-agents.ps1` or `scripts/install-agents.sh` from the target project directory. By default, install Researcher, Solution Architect, and Reviewer. Include Implementer only when explicitly requested.

## Safety and change control

- Public repository creation and publication are explicitly requested by the developer, but the owner/repository identity must still be correct.
- Do not expose or commit credentials.
- Do not force-push, rewrite history, overwrite an existing release tag, or delete an existing repository.
- Do not add CI secrets, deployment credentials, webhooks, or third-party services.
- Do not modify the target project into which this skill may later be installed; this task is only about publishing the package repository.
- Keep all claims about installation and validation evidence-based.
