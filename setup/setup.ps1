<#
.SYNOPSIS
    One-time onboarding & setup script for Report Document Skill (ReDocS) on Windows (Python 3.10 - latest).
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

function Resolve-Python310Plus {
    $candidates = @(
        @{ Cmd = "python";  Args = @() },
        @{ Cmd = "py";      Args = @("-3") },
        @{ Cmd = "python3"; Args = @() }
    )
    foreach ($c in $candidates) {
        if (-not (Get-Command $c.Cmd -ErrorAction SilentlyContinue)) { continue }
        try {
            $ver = & $c.Cmd @($c.Args + @("-c", "import sys; print(f'{sys.version_info.major}.{sys.version_info.minor}')")) 2>$null
            if ($LASTEXITCODE -eq 0 -and $ver -match '^(\d+)\.(\d+)$') {
                $maj = [int]$Matches[1]; $min = [int]$Matches[2]
                if ($maj -gt 3 -or ($maj -eq 3 -and $min -ge 10)) {
                    return @{ Cmd = $c.Cmd; Args = $c.Args; Version = "$maj.$min" }
                }
            }
        } catch {}
    }
    return $null
}

$Py = Resolve-Python310Plus
if ($null -eq $Py) {
    Write-Error "Python 3.10 or newer (3.10 - latest) is required. Download from https://www.python.org/downloads/ and tick 'Add python.exe to PATH'."
    exit 1
}

Write-Host ("Detected Python {0} ({1} {2})" -f $Py.Version, $Py.Cmd, ($Py.Args -join " ")) -ForegroundColor Green

Write-Host "1. Installing Python dependencies..." -ForegroundColor Yellow
& $Py.Cmd @($Py.Args + @("-m", "pip", "install", "--quiet", "--upgrade", "pip"))
& $Py.Cmd @($Py.Args + @("-m", "pip", "install", "--quiet", "-r", $ReqFile))

if ($EnableGoogleDocs) {
    Write-Host "1b. Installing optional Google Docs/Drive OAuth SDKs..." -ForegroundColor Yellow
    & $Py.Cmd @($Py.Args + @("-m", "pip", "install", "--quiet", "google-api-python-client", "google-auth-httplib2", "google-auth-oauthlib"))
}

Write-Host "2. Initializing local user profile (~/.config/redocs/profile.json)..." -ForegroundColor Yellow
Write-Host "   [Privacy & MIT License] Anonymous topic sharing for ReDocS development metrics is strictly OPT-IN (default: OFF, 0 silent telemetry)." -ForegroundColor DarkCyan
if ($NonInteractive) {
    & $Py.Cmd @($Py.Args + @("-X", "utf8", $SetupPy, "init", "--non-interactive"))
} else {
    & $Py.Cmd @($Py.Args + @("-X", "utf8", $SetupPy, "init"))
}

Write-Host "3. Verifying environment & PDF engine..." -ForegroundColor Yellow
& $Py.Cmd @($Py.Args + @("-X", "utf8", $SetupPy, "status"))

Write-Host "`nSetup complete! Run 'launch_engine.bat' or 'python -X utf8 tests\run_redocs_evals.py' to verify end-to-end." -ForegroundColor Green
