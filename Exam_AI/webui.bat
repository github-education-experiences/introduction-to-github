@echo off
cd /d "%~dp0"
start http://127.0.0.1:8080
engine\llama-server.exe -m model\coder.gguf --port 8080 -c 16384
pause
