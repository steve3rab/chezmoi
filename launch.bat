@echo off
setlocal
cd /d "%~dp0"

where py >nul 2>nul
if errorlevel 1 (
  echo [ERREUR] Python Launcher introuvable.
  echo Installe Python 3.11 ou 3.12 en 64 bits depuis https://www.python.org/downloads/windows/
  echo Coche "Add Python to PATH", puis relance ce fichier.
  pause
  exit /b 1
)

if not exist ".venv\Scripts\python.exe" (
  echo [INFO] Creation de l'environnement virtuel...
  py -3.12 -m venv .venv
  if errorlevel 1 (
    py -3.11 -m venv .venv
    if errorlevel 1 goto :error
  )
)

echo [INFO] Verification des dependances...
".venv\Scripts\python.exe" -m pip install --upgrade pip
if errorlevel 1 goto :error
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 goto :error

echo [INFO] Demarrage de TITAN AI STUDIO...
".venv\Scripts\python.exe" app.py
if errorlevel 1 goto :error
exit /b 0

:error
echo.
echo [ERREUR] Le lancement a echoue. Lis le message ci-dessus et consulte INSTALLATION.md.
pause
exit /b 1
