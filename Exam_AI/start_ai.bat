@echo off
cd /d "%~dp0"
title Exam_AI (optional AI mode)
if not exist "model\coder.gguf" goto nomodel
if not exist "engine\llama-cli.exe" goto nomodel
python ask.py
pause
exit /b 0
:nomodel
echo The AI engine or model is not installed. That is fine -
echo use start.bat, which answers without any AI.
pause
exit /b 1
