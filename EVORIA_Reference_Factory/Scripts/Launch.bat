@echo off
setlocal
chcp 65001 >nul
set "EVORIA_PYTHON=%~dp0..\.venv\Scripts\python.exe"
if not exist "%EVORIA_PYTHON%" (
  echo Environnement Python introuvable dans la Factory.
  exit /b 1
)
"%EVORIA_PYTHON%" -X utf8 "%~dp0..\App\factory.py" %*
set "EVORIA_STATUS=%errorlevel%"
if not "%EVORIA_STATUS%"=="0" if not defined EVORIA_HEADLESS pause
exit /b %EVORIA_STATUS%
