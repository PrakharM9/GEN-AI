# Activate the virtual environment
if (Test-Path "$PSScriptRoot\.venv\Scripts\Activate.ps1") {
    . "$PSScriptRoot\.venv\Scripts\Activate.ps1"
    Write-Host "Virtual Environment activated successfully!" -ForegroundColor Green
    python --version
} else {
    Write-Error "Virtual environment activation script not found at .venv\Scripts\Activate.ps1"
}
