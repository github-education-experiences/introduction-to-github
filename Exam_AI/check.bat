@echo off
cd /d "%~dp0"
cls
echo ==========================================================
echo   Exam_AI - CHECK MY ANSWER (no AI, no internet)
echo ==========================================================
echo   Paste the C++ you wrote (or the file name), then END.
echo   You get: compiles? runs? what the marker expects,
echo   and the list of things still missing, with line numbers.
echo ==========================================================
echo.
python check.py
if errorlevel 1 py check.py
pause
