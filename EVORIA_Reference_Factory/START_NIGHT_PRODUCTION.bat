@echo off
setlocal
call "%~dp0Scripts\Launch.bat" night %*
exit /b %errorlevel%
