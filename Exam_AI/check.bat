@echo off
cd /d "%~dp0"
setlocal
set "PYTHONPATH=%~dp0"
set "PYTHONUTF8=1"
set "PYTHONIOENCODING=utf-8"
set "BUNDLED=%~dp0runtime\python\python.exe"

if exist "%BUNDLED%" goto testruntime
rem --- runtime deleted: fall back to a Python installed on this PC -----------
python --version >nul 2>&1
if not errorlevel 1 goto pathpython
py -3 --version >nul 2>&1
if not errorlevel 1 goto pylauncher
goto nopython

:testruntime
rem --- the bundled python must be able to import its standard library ----
rem --- (python313.zip). If it cannot, this folder was not extracted whole. -
"%BUNDLED%" -c "import os, sys" >nul 2>&1
if errorlevel 1 goto testfallback
rem --- and it must be able to import this folder's own modules -----
"%BUNDLED%" -c "import specgen, diffnotes, compiler, templates" >nul 2>&1
if not errorlevel 1 goto bundled

:testfallback
python --version >nul 2>&1
if not errorlevel 1 goto pathpython
py -3 --version >nul 2>&1
if not errorlevel 1 goto pylauncher
goto brokenruntime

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

:brokenruntime
echo.
echo ==========================================================
echo   The bundled Python cannot find its standard library.
echo ==========================================================
echo   File that is missing:  runtime\python\python313.zip
echo.
echo   This happens when the zip is opened and the files are
echo   dragged out, or when an antivirus removes the library.
echo.
echo   Fix: right click Exam_AI.zip -^> Extract All -^> C:\
echo        then run setup.bat from C:\Exam_AI.
echo ==========================================================
echo.
pause
exit /b 1
