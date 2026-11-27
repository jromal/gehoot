@echo off
cd /d "%~dp0"
echo Building Geo Mega Quiz...
call npm run build
if %errorlevel% neq 0 (
    echo Build failed.
    pause
    exit /b %errorlevel%
)
echo Build OK. Starting dev server...
call npm run dev
pause
