@echo off
cd /d "%~dp0"
echo Building Exam_AI.zip next to this folder...
echo.
python make_zip.py
echo.
pause
