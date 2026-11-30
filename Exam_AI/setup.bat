@echo off
cd /d "%~dp0"
cls
echo ==========================================================
echo   Exam_AI - AUTOMATIC SETUP  (one double click)
echo ==========================================================
echo   This downloads the AI engine (26 MB) and the AI model
echo   (68 MB), then packs Exam_AI.zip ready for Moodle.
echo   It needs internet. It takes about 3 to 5 minutes.
echo ==========================================================
echo.

python --version >nul 2>&1
if errorlevel 1 goto nopython

python setup_downloads.py
if errorlevel 1 goto failed

echo.
echo ----------------------------------------------------------
echo   Step 2 of 3: checking the installation
echo ----------------------------------------------------------
python selfcheck.py

echo.
echo ----------------------------------------------------------
echo   Step 3 of 3: building Exam_AI.zip for Moodle
echo ----------------------------------------------------------
python make_zip.py
if errorlevel 1 goto zipwarn

echo.
echo ==========================================================
echo   ALL DONE. Upload Exam_AI.zip to Moodle Private files.
echo   For the exam itself: double click start.bat
echo ==========================================================
pause
exit /b 0

:zipwarn
echo.
echo The zip was created but with a warning shown above.
echo Read the message, or send it to your assistant.
pause
exit /b 1

:failed
echo.
echo ==========================================================
echo   SETUP DID NOT FINISH
echo ==========================================================
echo   Usually this means the internet dropped, or the
echo   downloads are blocked on this network.
echo   Run setup.bat again. If it keeps failing, open README.md
echo   section 2 and download the two files by hand.
echo ==========================================================
pause
exit /b 1

:nopython
echo.
echo ==========================================================
echo   PYTHON IS NOT INSTALLED
echo ==========================================================
echo   1. Go to  https://www.python.org/downloads/
echo   2. Download Python for Windows and run the installer.
echo   3. IMPORTANT: tick the box  "Add python.exe to PATH"
echo   4. Then run this setup.bat again.
echo ==========================================================
pause
exit /b 1
