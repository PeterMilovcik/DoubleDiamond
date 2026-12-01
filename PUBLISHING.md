# Publishing the Double Diamond Agent repository

This repository is designed to be published as a public GitHub repository named `DoubleDiamond` (owner: `PeterMilovcik`).

## Supported distribution channels

1. **Portable Agent Skill:** publish the skill with GitHub CLI `gh skill publish`. Users can install it into GitHub Copilot, Claude Code, Codex, and other supported hosts.
2. **Claude Code plugin:** the repository contains a Claude Code marketplace catalogue and plugin package with the skill and native specialist agents.
3. **Copilot and Codex specialist adapters:** users install the native agent files with `scripts/install-agents.ps1` or `scripts/install-agents.sh` after downloading/cloning the repository.

The canonical skill is at `plugins/double-diamond/skills/double-diamond/`. This path is intentionally nested: GitHub CLI discovers plugin skills under `plugins/{scope}/skills/*/SKILL.md`.

## Prerequisites

- A GitHub account and permission to create/push to the target public repository.
- Git installed and configured.
- GitHub CLI installed and authenticated (`gh auth login`).
- GitHub CLI version with `gh skill` support. The current documentation lists this feature as public preview; check `gh skill --help` and `gh version` because the interface can change.
- Optional for native Claude validation: Claude Code CLI installed.
- Python 3.11+ for `scripts/validate.py` (Codex agent TOML uses the standard-library `tomllib`).

## 1. Review repository identity and license

Repository: `PeterMilovcik/DoubleDiamond`.

Default release version: `0.2.0` (Git tag `v0.2.0`).

License (confirmed by the copyright holder): **PolyForm Shield 1.0.0**, with a separate paid commercial license for competing products (see `LICENSE` and `COMMERCIAL-LICENSE.md`). Identical copies of `LICENSE` ship inside `plugins/double-diamond/` and the skill folder. Copyright holder: Peter Miľovčík.

Update the marketplace owner display name in `.claude-plugin/marketplace.json` if you want to use your own name or organization. The marketplace plugin source is a local path (`./plugins/double-diamond`), so no GitHub owner placeholder is embedded in the manifest.

## 2. Validate the package

Run from the repository root:

```bash
python scripts/validate.py
bash -n scripts/install-agents.sh
gh skill publish --dry-run
```

If Claude Code is installed:

```bash
claude plugin validate ./plugins/double-diamond --strict
claude plugin validate . --strict
```

The second Claude command validates the marketplace catalogue and the plugin entry it contains. If native validation reports an issue, fix it before publishing. Do not treat the Python validator as a replacement for the host's own validator.

## 3. Create and push the public GitHub repository

The target is `PeterMilovcik/DoubleDiamond`. If the repository already exists, clone it first or add it as the remote instead of trying to create it again.

From the extracted repository root:

```bash
git init -b main
git add .
git commit -m "Prepare Double Diamond Agent v0.2.0"
gh repo create PeterMilovcik/DoubleDiamond --public --source . --remote origin --push
```

If the remote repository already exists:

```bash
git remote add origin https://github.com/PeterMilovcik/DoubleDiamond.git
git push -u origin main
```

Confirm the repository is public and the intended branch has been pushed before creating a release.

## 4. Publish the Agent Skill release

Run from the repository root:

```bash
gh skill publish --dry-run
gh skill publish --tag v0.2.0
```

The publishing command validates discovered skills, adds the `agent-skills` repository topic where needed, and creates a GitHub release. The command is currently public preview. Check its output and do not assume success until the release is visible.

If `v0.2.0` already exists, do not overwrite or move the tag. Bump the version in the skill metadata and Claude plugin/marketplace manifests, update `CHANGELOG.md`, commit, push, and publish a new patch/minor tag such as `v0.2.1`.

## 5. Verify the published repository and release

```bash
gh repo view PeterMilovcik/DoubleDiamond
gh release view v0.2.0 --repo PeterMilovcik/DoubleDiamond
gh skill preview PeterMilovcik/DoubleDiamond double-diamond
```

Test installation in a disposable project directory where practical:

```bash
gh skill install PeterMilovcik/DoubleDiamond double-diamond@v0.2.0 --agent codex --scope project
```

Do not test by overwriting a developer's real project skill directory.

## 6. User installation commands

### Portable skill (all three primary hosts)

```bash
# GitHub Copilot
gh skill install PeterMilovcik/DoubleDiamond double-diamond@v0.2.0 --agent github-copilot --scope project

# Claude Code
gh skill install PeterMilovcik/DoubleDiamond double-diamond@v0.2.0 --agent claude-code --scope project

# Codex
gh skill install PeterMilovcik/DoubleDiamond double-diamond@v0.2.0 --agent codex --scope project
```

### Full Claude Code plugin

```text
/plugin marketplace add PeterMilovcik/DoubleDiamond
/plugin install double-diamond@double-diamond-marketplace
```

### Copilot or Codex specialists

Clone the repository and run the installer from the target project's root:

```powershell
pwsh /path/to/DoubleDiamond/scripts/install-agents.ps1 -Harness github-copilot
pwsh /path/to/DoubleDiamond/scripts/install-agents.ps1 -Harness codex
```

Add `-IncludeImplementer` only when there is a real need for bounded parallel implementation.

## Release checklist

- [ ] Correct GitHub owner and repository slug confirmed.
- [ ] Public visibility confirmed.
- [x] License reviewed (PolyForm Shield 1.0.0 + commercial license for competing products).
- [ ] Version in `SKILL.md`, Claude plugin manifest, marketplace entry, and changelog is consistent.
- [ ] `python scripts/validate.py` passes.
- [ ] `gh skill publish --dry-run` passes and discovers the expected skill.
- [ ] Claude plugin and marketplace native validation passes (when Claude CLI is available).
- [ ] Changes committed and pushed.
- [ ] Release tag created without moving/overwriting an existing tag.
- [ ] Repository, release, and skill preview verified.
- [ ] Installation commands and any limitations communicated to the user.
