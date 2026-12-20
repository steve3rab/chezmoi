@echo off
setlocal
cd /d "%~dp0"
set "GODOT_EXE="
where godot >nul 2>nul
if not errorlevel 1 set "GODOT_EXE=godot"
if not defined GODOT_EXE if exist "%ProgramFiles%\Godot\Godot_v4.exe" set "GODOT_EXE=%ProgramFiles%\Godot\Godot_v4.exe"
if not defined GODOT_EXE if exist "%USERPROFILE%\Téléchargements\Godot\Godot_v4*.exe" for %%G in ("%USERPROFILE%\Téléchargements\Godot\Godot_v4*.exe") do set "GODOT_EXE=%%~fG"
if not defined GODOT_EXE if exist "%USERPROFILE%\Téléchargements\Godot\Godot*.exe" for %%G in ("%USERPROFILE%\Téléchargements\Godot\Godot*.exe") do set "GODOT_EXE=%%~fG"
if not defined GODOT_EXE if exist "%USERPROFILE%\Downloads\Godot\Godot_v4*.exe" for %%G in ("%USERPROFILE%\Downloads\Godot\Godot_v4*.exe") do set "GODOT_EXE=%%~fG"
if not defined GODOT_EXE if exist "%USERPROFILE%\Downloads\Godot\Godot*.exe" for %%G in ("%USERPROFILE%\Downloads\Godot\Godot*.exe") do set "GODOT_EXE=%%~fG"
if not defined GODOT_EXE (
  echo Godot 4.x est necessaire pour afficher les personnages 3D.
  echo Telecharge-le gratuitement : https://godotengine.org/download/windows/
  start "" "https://godotengine.org/download/windows/"
  pause
  exit /b 1
)
if /I "%GODOT_EXE%"=="godot" (godot --path "%~dp0godot") else ("%GODOT_EXE%" --path "%~dp0godot")
if errorlevel 1 (
  echo Godot n'a pas pu lancer le projet. Verifie l'installation de Godot 4.x.
  pause
  exit /b 1
)
