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
"%BUNDLED%" -c "import answer, grade, spec_builder, notes_diff, notes_writer, toolchain, catalog" >nul 2>&1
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
echo   DSA_Kit - CHECK MY ANSWER
echo ==========================================================
echo   Paste the C++ you wrote (or the file name), then END.
echo ==========================================================
"%BUNDLED%" grade.py
goto done

:pathpython
python grade.py
goto done

:pylauncher
py -3 grade.py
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
echo   DSA_Kit.zip, so this means the folder was copied without
echo   it, or an antivirus removed it.
echo.
echo   Fix: extract DSA_Kit.zip again, all of it.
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
echo   Fix: right click DSA_Kit.zip -^> Extract All -^> C:\
echo        then run setup.bat from C:\DSA_Kit.
echo ==========================================================
echo.
pause
exit /b 1
