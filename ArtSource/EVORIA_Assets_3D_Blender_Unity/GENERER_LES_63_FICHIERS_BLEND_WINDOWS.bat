@echo off
cd /d "%~dp0"
echo =================================================================
echo   EVORIA - Creation automatique des 63 fichiers Blender (.blend)
echo =================================================================

set "BLENDER_BIN="
if exist "C:\Program Files\Blender Foundation\Blender 4.3\blender.exe" set "BLENDER_BIN=C:\Program Files\Blender Foundation\Blender 4.3\blender.exe"
if exist "C:\Program Files\Blender Foundation\Blender 4.2\blender.exe" set "BLENDER_BIN=C:\Program Files\Blender Foundation\Blender 4.2\blender.exe"
if exist "C:\Program Files\Blender Foundation\Blender 4.1\blender.exe" set "BLENDER_BIN=C:\Program Files\Blender Foundation\Blender 4.1\blender.exe"
if exist "C:\Program Files\Blender Foundation\Blender 4.0\blender.exe" set "BLENDER_BIN=C:\Program Files\Blender Foundation\Blender 4.0\blender.exe"
if exist "C:\Program Files\Blender Foundation\Blender 3.6\blender.exe" set "BLENDER_BIN=C:\Program Files\Blender Foundation\Blender 3.6\blender.exe"

if "%BLENDER_BIN%"=="" (
    where blender >nul 2>nul
    if %ERRORLEVEL% EQU 0 set "BLENDER_BIN=blender"
)

if "%BLENDER_BIN%"=="" (
    echo [INFO] Blender n'a pas ete trouve automatiquement.
    echo Installez Blender depuis https://www.blender.org/download/ ou utilisez directement les 63 fichiers .fbx dans Unity !
    pause
    exit /b 1
)

"%BLENDER_BIN%" --background --python generer_tous_les_blend.py
echo.
echo SUCCES ! Vos 63 fichiers .blend sont prets !
pause
