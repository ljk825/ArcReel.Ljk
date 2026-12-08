@echo off
setlocal
chcp 65001 >nul

for /f "tokens=5" %%P in ('netstat -ano ^| findstr /C:":1241" ^| findstr /C:"LISTENING"') do taskkill /F /PID %%P >nul 2>&1

echo ArcReel stopped.
