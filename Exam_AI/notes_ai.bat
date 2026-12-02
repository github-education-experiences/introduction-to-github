@echo off
cd /d "%~dp0"
cls
echo ==========================================================
echo   Exam_AI - solver + model advice (--ai)
echo ==========================================================
echo   Same as start.bat, but section 9 of the notes is written
echo   by the local model in model\ as well.
echo   The model's paragraph is experimental: sections 1-8 of
echo   the notes are the checked ones.
echo ==========================================================
echo.
python solve.py --ai
if errorlevel 1 py solve.py --ai
pause
