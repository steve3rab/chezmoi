@echo off
setlocal
cd /d "%~dp0"

where py >nul 2>nul
if errorlevel 1 (
  echo [ERREUR] Python Install Manager / lanceur py introuvable.
  echo Installe Python 3.15.3 depuis https://www.python.org/downloads/release/python-3153/
  pause
  exit /b 1
)

echo [INFO] Verification de Python 3.15.3...
py -3.15 -c "import sys; raise SystemExit(0 if sys.version_info[:3] == (3,15,3) else 1)" >nul 2>nul
if errorlevel 1 (
  echo [INFO] Python 3.15.3 n'est pas installe.
  echo Avec le Python Install Manager, execute : py install 3.15.3
  echo Puis relance launch.bat.
  pause
  exit /b 1
)

if exist ".venv\Scripts\python.exe" (
  ".venv\Scripts\python.exe" -c "import sys; raise SystemExit(0 if sys.version_info[:3] == (3,15,3) else 1)" >nul 2>nul
  if errorlevel 1 (
    echo [INFO] Recreation de l'environnement virtuel pour Python 3.15.3...
    rmdir /s /q ".venv"
    if errorlevel 1 goto :error
  )
)

if not exist ".venv\Scripts\python.exe" (
  echo [INFO] Creation de l'environnement virtuel Python 3.15.3...
  py -3.15 -m venv .venv
  if errorlevel 1 goto :error
)

echo [INFO] Verification des dependances...
".venv\Scripts\python.exe" -m pip install --upgrade pip
if errorlevel 1 goto :error
".venv\Scripts\python.exe" -m pip install -r requirements.txt
if errorlevel 1 goto :error

echo [INFO] Demarrage de TITAN AI STUDIO avec Python 3.15.3...
".venv\Scripts\python.exe" app.py
if errorlevel 1 goto :error
exit /b 0

:error
echo.
echo [ERREUR] Le lancement a echoue. Lis le message ci-dessus et consulte INSTALLATION.md.
pause
exit /b 1
