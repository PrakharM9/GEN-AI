@echo off
if exist "%~dp0.venv\Scripts\activate.bat" (
    call "%~dp0.venv\Scripts\activate.bat"
    echo Virtual Environment activated successfully!
    python --version
) else (
    echo Error: Virtual environment activation script not found.
)
