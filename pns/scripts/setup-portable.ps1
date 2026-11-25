[CmdletBinding()]
param(
    [string]$Python = 'py',
    [switch]$CoreOnly,
    [switch]$WithJit,
    [switch]$WithCaseTools
)
$ErrorActionPreference = 'Stop'
$appRoot = Join-Path (Split-Path $PSScriptRoot -Parent) 'reconstructed'
$venvPath = Join-Path $appRoot '.venv'
$projectPython = Join-Path $venvPath 'Scripts\python.exe'
$selector = @()
if ([IO.Path]::GetFileNameWithoutExtension($Python) -eq 'py') { $selector = @('-3.12') }

if (-not (Test-Path -LiteralPath $projectPython)) {
    $versionProbe = & $Python @selector -c 'import sys,struct; print(str(sys.version_info.major)+chr(46)+str(sys.version_info.minor)+chr(47)+str(struct.calcsize(chr(80))*8))'
    if ($LASTEXITCODE -ne 0 -or $versionProbe.Trim() -ne '3.12/64') {
        throw 'Python 3.12 x64 is required; use -Python with its absolute executable path.'
    }
    & $Python @selector -m venv $venvPath
    if ($LASTEXITCODE -ne 0) { throw 'Cannot create project-local virtual environment.' }
}
$requirements = @()
if (-not $CoreOnly) { $requirements += 'requirements-gui.txt' }
if ($WithJit) { $requirements += 'requirements-jit.txt' }
if ($WithCaseTools) { $requirements += 'requirements-case-tools.txt' }
foreach ($file in $requirements) {
    & $projectPython -m pip install --disable-pip-version-check -r (Join-Path $appRoot $file)
    if ($LASTEXITCODE -ne 0) { throw "Dependency installation failed: $file" }
}
Write-Output "Project Python: $projectPython"
Write-Output 'Ready. Run reconstructed\run-owner.cmd, or run tests from reconstructed.'
