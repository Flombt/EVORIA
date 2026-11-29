@echo off
setlocal
call "%~dp0Scripts\Launch.bat" export %*
exit /b %errorlevel%
