@echo off
setlocal
call "%~dp0Scripts\Launch.bat" stop %*
exit /b %errorlevel%
