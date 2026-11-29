@echo off
setlocal
call "%~dp0Scripts\Launch.bat" pause %*
exit /b %errorlevel%
