<#
.SYNOPSIS
    One-time onboarding & setup script for Report Document Skill (ReDocS) on Windows.
.EXAMPLE
    powershell -ExecutionPolicy Bypass -File setup\setup.ps1
#>
param(
    [switch]$NonInteractive,
    [switch]$EnableGoogleDocs
)

$ErrorActionPreference = "Stop"
$RepoRoot = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
$ReqFile = Join-Path $PSScriptRoot "requirements.txt"
$SetupPy = Join-Path $RepoRoot "skills\redocs\scripts\redocs_setup.py"

Write-Host "=== Report Document Skill (ReDocS) One-Time Setup ===" -ForegroundColor Cyan

if (-not (Get-Command python -ErrorAction SilentlyContinue)) {
    Write-Error "Python 3.10+ is required. Install Python first."
    exit 1
}

Write-Host "1. Installing Python dependencies..." -ForegroundColor Yellow
pip install --quiet -r $ReqFile

if ($EnableGoogleDocs) {
    Write-Host "1b. Installing optional Google Docs/Drive OAuth SDKs..." -ForegroundColor Yellow
    pip install --quiet google-api-python-client google-auth-httplib2 google-auth-oauthlib
}

Write-Host "2. Initializing local user profile (~/.config/redocs/profile.json)..." -ForegroundColor Yellow
Write-Host "   [Privacy & MIT License] Anonymous topic sharing for ReDocS development metrics is strictly OPT-IN (default: OFF, 0 silent telemetry)." -ForegroundColor DarkCyan
if ($NonInteractive) {
    python $SetupPy init --non-interactive
} else {
    python $SetupPy init
}

Write-Host "3. Verifying environment & PDF engine..." -ForegroundColor Yellow
python $SetupPy status

Write-Host "`nSetup complete! Run 'python tests\run_redocs_evals.py' to verify end-to-end." -ForegroundColor Green
