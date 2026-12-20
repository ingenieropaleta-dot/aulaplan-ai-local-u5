@echo off
REM Practica 5.3 · Atajo: abre PowerShell en la practica con el entorno activo y corre este paso
cd /d "%~dp0.."
start "Practica 5.3" powershell -NoExit -ExecutionPolicy Bypass -Command "& { . ..\.venv\Scripts\Activate.ps1; Write-Host -ForegroundColor DarkGray 'PS> python prueba_soberania.py'; python prueba_soberania.py }"
