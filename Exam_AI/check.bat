@echo off
cd /d "%~dp0"
setlocal
set "PYTHONPATH=%~dp0"
set "PYTHONUTF8=1"
set "PYTHONIOENCODING=utf-8"
set "BUNDLED=%~dp0runtime\python\python.exe"

if exist "%BUNDLED%" goto bundled
rem --- runtime deleted: fall back to a Python installed on this PC -----------
python --version >nul 2>&1
if not errorlevel 1 goto pathpython
py -3 --version >nul 2>&1
if not errorlevel 1 goto pylauncher
goto nopython

:bundled
cls
echo ==========================================================
echo   Exam_AI - CHECK MY ANSWER
echo ==========================================================
echo   Paste the C++ you wrote (or the file name), then END.
echo ==========================================================
"%BUNDLED%" check.py
goto done

:pathpython
python check.py
goto done

:pylauncher
py -3 check.py
goto done

:done
pause
exit /b 0

:nopython
echo.
echo ==========================================================
echo   The Python runtime is missing from this folder.
echo ==========================================================
echo   It lives in  runtime\python\python.exe  and ships inside
echo   Exam_AI.zip, so this means the folder was copied without
echo   it, or an antivirus removed it.
echo.
echo   Fix: extract Exam_AI.zip again, all of it.
echo   Nothing has to be installed - Python is already inside.
echo ==========================================================
echo.
pause
exit /b 1
