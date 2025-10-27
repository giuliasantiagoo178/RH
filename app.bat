@echo off
REM wrapper to run the project's app.py using the venv python
REM Usage: app [args]

:: change to the script directory
pushd "%~dp0"
:: run python from the venv to execute app.py (pass through any args)
"%~dp0venv\Scripts\python.exe" -u -c "from app import app; app.run(debug=False)" %*
:: return to previous dir
popd
