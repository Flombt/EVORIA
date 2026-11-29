@echo off
setlocal
call "%~dp0Scripts\Launch.bat" open %*
exit /b %errorlevel%
