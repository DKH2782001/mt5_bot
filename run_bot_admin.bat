@echo off
REM Chạy bot với quyền Administrator trên port 5000
REM Cần chạy Command Prompt/PowerShell với quyền Admin

cd /d "%~dp0"
echo.
echo ========================================
echo   Starting Trading Bot on Port 5000
echo   (Requires Administrator Rights)
echo ========================================
echo.

python main.py

pause
