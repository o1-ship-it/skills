param(
    [Parameter(Mandatory = $true)]
    [string]$Task,
    [string]$Codex = "codex",
    [switch]$Preview
)
$ErrorActionPreference = "Stop"
$guidePath = Join-Path $PSScriptRoot "../examples/research-session.txt"
$guide = (Get-Content -LiteralPath $guidePath -Raw -Encoding UTF8).Trim()
$prompt = $guide + [Environment]::NewLine + $Task
$client = Get-Command -Name $Codex -CommandType Application,ExternalScript | Select-Object -First 1
if (-not $client -or $client.Source -match '\.(cmd|bat)$') {
    throw "Use -Codex with a Codex .exe or .ps1 path."
}
$flags = & $client.Source features list
if ($LASTEXITCODE -ne 0) { throw "Unable to read Codex features." }
$options = @()
if ($flags -match '^omit_skill_descriptions\s+') {
    $options += @("--disable", "omit_skill_descriptions")
}
if ($Preview) {
    Write-Output ($options -join " ")
    Write-Output $prompt
    return
}
& $client.Source @options $prompt
