@echo off
cd /d "%~dp0"
cls
echo ==========================================================
echo   Exam_AI - AUTOMATIC SETUP  (one double click)
echo ==========================================================
echo   Downloads the AI engine (26 MB) and a 1 GB instruction model
echo   (Qwen2.5-1.5B). The model stays out of Exam_AI.zip.
echo   Needs internet. Needs a fast line: about 5 to 15 minutes.
echo ==========================================================
echo.

set PY=python
%PY% --version >nul 2>&1
if not errorlevel 1 goto havepython
set PY=py
%PY% --version >nul 2>&1
if not errorlevel 1 goto havepython
goto nopython

:havepython
%PY% setup_downloads.py
if errorlevel 1 goto failed

echo.
echo ----------------------------------------------------------
echo   Step 2 of 3: checking the installation
echo ----------------------------------------------------------
%PY% selfcheck.py

echo.
echo ----------------------------------------------------------
echo   Step 3 of 3: building Exam_AI.zip for Moodle
echo ----------------------------------------------------------
%PY% make_zip.py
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
echo   The engine may already be fine - running setup.bat again
echo   only re-downloads what is still missing.
echo.
echo   If the model download keeps failing, do this by hand:
echo     1. open  https://huggingface.co/models?search=Falcon-H1-Tiny-Coder
echo     2. open the GGUF repository and download the Q4_K_M file
echo     3. rename it to  coder.gguf  and put it in the model folder
echo     4. run setup.bat again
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
