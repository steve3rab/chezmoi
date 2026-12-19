$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $MyInvocation.MyCommand.Path
$GodotAssets = Join-Path $Root "godot/assets/animations"
$Archive = Join-Path $env:TEMP "KinemIQ_Free_Animations_CC0_GLB.zip"
$Extract = Join-Path $env:TEMP "Titan_KinemIQ_Animations"
$Url = "https://github.com/Kinemiq/free-game-animations/releases/download/v1.0/KinemIQ_Free_Animations_CC0_GLB.zip"
Write-Host "Téléchargement des animations GLB CC0..."
Invoke-WebRequest -Uri $Url -OutFile $Archive
if (Test-Path $Extract) { Remove-Item $Extract -Recurse -Force }
New-Item -ItemType Directory -Force -Path $Extract | Out-Null
Expand-Archive -Path $Archive -DestinationPath $Extract -Force
New-Item -ItemType Directory -Force -Path $GodotAssets | Out-Null
Get-ChildItem $GodotAssets -Filter "*.glb" -Recurse -ErrorAction SilentlyContinue | Remove-Item -Force
Get-ChildItem $Extract -Filter "*.glb" -Recurse | ForEach-Object { Copy-Item $_.FullName (Join-Path $GodotAssets $_.Name) -Force }
$files = @(Get-ChildItem $GodotAssets -Filter "*.glb" -Recurse)
if ($files.Count -eq 0) { throw "Aucun fichier GLB trouvé dans l'archive téléchargée." }
Write-Host "$($files.Count) fichier(s) GLB installé(s) dans $GodotAssets"
Write-Host "Lance launch_godot.bat pour importer les ressources."
