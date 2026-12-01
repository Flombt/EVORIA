@echo off
cd /d "%~dp0"
set "BLENDER_BIN=blender"
rem Prend la version de Blender installee la plus recente (4.2, 4.3, 4.5, 5.x...)
for /d %%D in ("C:\Program Files\Blender Foundation\Blender *") do if exist "%%D\blender.exe" set "BLENDER_BIN=%%D\blender.exe"
"%BLENDER_BIN%" --background --python generer_tous_les_blend.py
pause
