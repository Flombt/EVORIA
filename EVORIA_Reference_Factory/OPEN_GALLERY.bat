@echo off
setlocal
call "%~dp0Scripts\Launch.bat" gallery %*
exit /b %errorlevel%
