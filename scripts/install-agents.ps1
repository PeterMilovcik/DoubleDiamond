[CmdletBinding(SupportsShouldProcess = $true)]
param(
    [Parameter(Mandatory = $true)]
    [ValidateSet('claude-code', 'github-copilot', 'codex')]
    [string]$Harness,

    [switch]$IncludeImplementer,
    [switch]$Force
)

$ErrorActionPreference = 'Stop'
$repoRoot = (Resolve-Path (Join-Path $PSScriptRoot '..')).Path
$skillSource = Join-Path $repoRoot 'plugins/double-diamond/skills/double-diamond'

if (-not (Test-Path (Join-Path $skillSource 'SKILL.md'))) {
    throw "Skill source was not found: $skillSource"
}

switch ($Harness) {
    'claude-code' {
        $skillParent = '.claude/skills'
        $agentSource = Join-Path $repoRoot 'plugins/double-diamond/agents'
        $agentTarget = '.claude/agents'
        $extension = '.md'
    }
    'github-copilot' {
        $skillParent = '.github/skills'
        $agentSource = Join-Path $repoRoot 'adapters/github-copilot/agents'
        $agentTarget = '.github/agents'
        $extension = '.agent.md'
    }
    'codex' {
        $skillParent = '.agents/skills'
        $agentSource = Join-Path $repoRoot 'adapters/codex/agents'
        $agentTarget = '.codex/agents'
        $extension = '.toml'
    }
}

if ($Harness -eq 'codex') {
    $sourceFiles = @('dd_researcher.toml', 'dd_solution_architect.toml', 'dd_reviewer.toml')
    if ($IncludeImplementer) { $sourceFiles += 'dd_implementer.toml' }
} else {
    $sourceFiles = @(
        "dd-researcher$extension",
        "dd-solution-architect$extension",
        "dd-reviewer$extension"
    )
    if ($IncludeImplementer) { $sourceFiles += "dd-implementer$extension" }
}


$projectRoot = (Get-Location).Path
$skillTarget = Join-Path $projectRoot (Join-Path $skillParent 'double-diamond')
$agentDestination = Join-Path $projectRoot $agentTarget

foreach ($name in $sourceFiles) {
    if (-not (Test-Path (Join-Path $agentSource $name))) {
        throw "Expected agent adapter is missing: $(Join-Path $agentSource $name)"
    }
}

if ((Test-Path $skillTarget) -and -not $Force) {
    throw "The skill already exists at '$skillTarget'. Re-run with -Force to replace this skill directory."
}

$conflicts = @($sourceFiles | Where-Object { Test-Path (Join-Path $agentDestination $_) })
if ($conflicts.Count -gt 0 -and -not $Force) {
    throw "Agent files already exist in '$agentDestination': $($conflicts -join ', '). Re-run with -Force to replace these files."
}

if ($PSCmdlet.ShouldProcess($skillTarget, 'Install Double Diamond skill')) {
    New-Item -ItemType Directory -Path (Split-Path $skillTarget -Parent) -Force | Out-Null
    if (Test-Path $skillTarget) {
        Remove-Item -LiteralPath $skillTarget -Recurse -Force
    }
    Copy-Item -LiteralPath $skillSource -Destination $skillTarget -Recurse
}

if ($PSCmdlet.ShouldProcess($agentDestination, "Install $($sourceFiles.Count) $Harness specialist agent(s)")) {
    New-Item -ItemType Directory -Path $agentDestination -Force | Out-Null
    foreach ($name in $sourceFiles) {
        Copy-Item -LiteralPath (Join-Path $agentSource $name) -Destination (Join-Path $agentDestination $name) -Force:$Force
    }
}

Write-Host "Installed Double Diamond for $Harness in $projectRoot"
Write-Host "Skill:  $skillTarget"
Write-Host "Agents: $agentDestination"
if (-not $IncludeImplementer) {
    Write-Host 'Implementer was not installed. Add -IncludeImplementer to install it.'
}
