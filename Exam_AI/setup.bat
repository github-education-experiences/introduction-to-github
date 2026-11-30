@echo off
cd /d "%~dp0"
echo ==================================================
echo  Exam_AI one-time setup - needs internet
echo  Step 1: llama.cpp Windows engine   about 26 MB
echo  Step 2: Falcon-H1-Tiny-Coder-90M   about 68 MB
echo ==================================================
echo.
python setup_downloads.py
if errorlevel 1 goto failed
echo.
echo Setup finished. Run selfcheck.bat, then start.bat.
pause
exit /b 0
:failed
echo.
echo Setup did NOT finish. Check the internet connection and run setup.bat again.
pause
exit /b 1
