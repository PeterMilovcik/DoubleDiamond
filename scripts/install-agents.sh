#!/usr/bin/env bash
set -euo pipefail

usage() {
  cat <<'USAGE'
Usage:
  ./scripts/install-agents.sh --harness claude-code|github-copilot|codex [--include-implementer] [--force]

Installs the Double Diamond skill and the selected harness-specific specialist agents
into the current working directory (the target project).
USAGE
}

HARNESS=''
INCLUDE_IMPLEMENTER=false
FORCE=false

while [[ $# -gt 0 ]]; do
  case "$1" in
    --harness)
      [[ $# -ge 2 ]] || { usage; exit 2; }
      HARNESS="$2"
      shift 2
      ;;
    --include-implementer)
      INCLUDE_IMPLEMENTER=true
      shift
      ;;
    --force)
      FORCE=true
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "Unknown argument: $1" >&2
      usage
      exit 2
      ;;
  esac
done

case "$HARNESS" in
  claude-code)
    SKILL_PARENT='.claude/skills'
    AGENT_SOURCE='plugins/double-diamond/agents'
    AGENT_TARGET='.claude/agents'
    EXTENSION='.md'
    FILES=("dd-researcher$EXTENSION" "dd-solution-architect$EXTENSION" "dd-reviewer$EXTENSION")
    if [[ "$INCLUDE_IMPLEMENTER" == true ]]; then FILES+=("dd-implementer$EXTENSION"); fi
    ;;
  github-copilot)
    SKILL_PARENT='.github/skills'
    AGENT_SOURCE='adapters/github-copilot/agents'
    AGENT_TARGET='.github/agents'
    EXTENSION='.agent.md'
    FILES=("dd-researcher$EXTENSION" "dd-solution-architect$EXTENSION" "dd-reviewer$EXTENSION")
    if [[ "$INCLUDE_IMPLEMENTER" == true ]]; then FILES+=("dd-implementer$EXTENSION"); fi
    ;;
  codex)
    SKILL_PARENT='.agents/skills'
    AGENT_SOURCE='adapters/codex/agents'
    AGENT_TARGET='.codex/agents'
    EXTENSION='.toml'
    FILES=("dd_researcher$EXTENSION" "dd_solution_architect$EXTENSION" "dd_reviewer$EXTENSION")
    if [[ "$INCLUDE_IMPLEMENTER" == true ]]; then FILES+=("dd_implementer$EXTENSION"); fi
    ;;
  *)
    echo "A valid --harness is required." >&2
    usage
    exit 2
    ;;
esac

REPO_ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
SKILL_SOURCE="$REPO_ROOT/plugins/double-diamond/skills/double-diamond"
[[ -f "$SKILL_SOURCE/SKILL.md" ]] || { echo "Missing skill source: $SKILL_SOURCE" >&2; exit 1; }

PROJECT_ROOT="$PWD"
SKILL_TARGET="$PROJECT_ROOT/$SKILL_PARENT/double-diamond"
AGENT_SOURCE_PATH="$REPO_ROOT/$AGENT_SOURCE"
AGENT_TARGET_PATH="$PROJECT_ROOT/$AGENT_TARGET"

for file in "${FILES[@]}"; do
  [[ -f "$AGENT_SOURCE_PATH/$file" ]] || { echo "Missing agent adapter: $AGENT_SOURCE_PATH/$file" >&2; exit 1; }
done

if [[ -e "$SKILL_TARGET" && "$FORCE" != true ]]; then
  echo "Skill already exists at '$SKILL_TARGET'. Use --force to replace it." >&2
  exit 1
fi

for file in "${FILES[@]}"; do
  if [[ -e "$AGENT_TARGET_PATH/$file" && "$FORCE" != true ]]; then
    echo "Agent file already exists: '$AGENT_TARGET_PATH/$file'. Use --force to replace selected files." >&2
    exit 1
  fi
done

mkdir -p "$(dirname "$SKILL_TARGET")" "$AGENT_TARGET_PATH"
if [[ -e "$SKILL_TARGET" ]]; then
  rm -rf -- "$SKILL_TARGET"
fi
cp -R "$SKILL_SOURCE" "$SKILL_TARGET"

for file in "${FILES[@]}"; do
  cp -f "$AGENT_SOURCE_PATH/$file" "$AGENT_TARGET_PATH/$file"
done

printf 'Installed Double Diamond for %s in %s\n' "$HARNESS" "$PROJECT_ROOT"
printf 'Skill:  %s\nAgents: %s\n' "$SKILL_TARGET" "$AGENT_TARGET_PATH"
if [[ "$INCLUDE_IMPLEMENTER" != true ]]; then
  echo 'Implementer was not installed. Add --include-implementer to install it.'
fi
