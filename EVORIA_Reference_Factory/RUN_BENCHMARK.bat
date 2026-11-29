@echo off
setlocal
call "%~dp0Scripts\Launch.bat" benchmark %*
exit /b %errorlevel%
