# Open Copilot-oriented hint for an agent (Windows)
param(
    [Parameter(Mandatory = $true)]
    [string] $AgentId
)

$map = @{
    "2.2"  = "prompts/agents/12-sysrs-testability.md"
    "12"   = "prompts/agents/12-sysrs-testability.md"
    "2.4"  = "prompts/agents/14-srs-testability-gateway.md"
    "14"   = "prompts/agents/14-srs-testability-gateway.md"
    "3.1"  = "prompts/agents/31-testspec-draft.md"
    "31"   = "prompts/agents/31-testspec-draft.md"
    "3.2"  = "prompts/agents/32-testspec-coverage.md"
    "32"   = "prompts/agents/32-testspec-coverage.md"
}

$root = Split-Path -Parent $PSScriptRoot
if (-not $map.ContainsKey($AgentId)) {
    Write-Error "Unknown agent ID: $AgentId. See AGENTS.md"
    exit 1
}

$prompt = Join-Path $root $map[$AgentId]
Write-Host "Copilot: open this file in chat context:"
Write-Host $prompt
Write-Host ""
Write-Host "Example message:"
Write-Host "Follow $prompt for the active .rst / .md file."
