@echo off
cd /d "%~dp0"
where node >nul 2>nul && (set SERVE_FRONTEND=1& node backend\server.cjs& exit /b)
start "" "%~dp0frontend\index.html"
