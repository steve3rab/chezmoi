@echo off
cd /d "%~dp0"
if not exist ".venv\Scripts\python.exe" (
  echo Creation de l'environnement Python...
  py -3 -m venv .venv
  if errorlevel 1 (
    echo Python 3 n'a pas ete trouve. Installe Python 3.11 ou 3.12 depuis python.org.
    pause
    exit /b 1
  )
)
call ".venv\Scripts\activate.bat"
python -m pip install --upgrade pip
pip install -r requirements.txt
python app.py
pause
