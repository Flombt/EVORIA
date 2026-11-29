@echo off
setlocal
call "%~dp0Scripts\Launch.bat" resume %*
exit /b %errorlevel%
