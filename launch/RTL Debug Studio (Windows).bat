@echo off
REM Double-click to start RTL Debug Studio. First start installs what it needs (about a minute).
cd /d "%~dp0\.."
where py >nul 2>nul && (set PY=py -3) || (set PY=python)
if not exist .venv\Scripts\python.exe (
  echo First start: setting up, one time...
  %PY% -m venv .venv || goto fail
  .venv\Scripts\python -m pip install -q --upgrade pip
  .venv\Scripts\python -m pip install -q -r requirements-desktop.txt || goto fail
)
where iverilog >nul 2>nul || if not exist C:\iverilog\bin\iverilog.exe if not exist C:\oss-cad-suite\bin\iverilog.exe echo Note: Icarus Verilog not found. See docs\APP.md, "Windows".
.venv\Scripts\python -m rtl_agent app
goto :eof
:fail
echo Setup failed. Is Python 3.10 or newer installed? Get it from python.org and tick "Add to PATH".
pause
