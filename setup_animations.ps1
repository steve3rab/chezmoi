$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $MyInvocation.MyCommand.Path
$GodotAssets = Join-Path $Root "godot/assets/animations"
$Archive = Join-Path $env:TEMP "KinemIQ_Free_Animations_CC0_GLB.zip"
$Extract = Join-Path $env:TEMP "Titan_KinemIQ_Animations"
$Url = "https://github.com/Kinemiq/free-game-animations/releases/download/v1.0/KinemIQ_Free_Animations_CC0_GLB.zip"
$ExpectedSha256 = "64ca5ab4a92c9da079c5e88ca509391b0a58a24ccf2a1307b16e2f0fc6b23ffc"

Write-Host "Téléchargement de la bibliothèque officielle KinemIQ..."
Invoke-WebRequest -Uri $Url -OutFile $Archive
$ActualSha256 = (Get-FileHash -Path $Archive -Algorithm SHA256).Hash.ToLowerInvariant()
if ($ActualSha256 -ne $ExpectedSha256) {
    throw "Empreinte SHA-256 incorrecte. Archive rejetée. Attendu: $ExpectedSha256 ; reçu: $ActualSha256"
}
if (Test-Path $Extract) { Remove-Item $Extract -Recurse -Force }
New-Item -ItemType Directory -Force -Path $Extract | Out-Null
Expand-Archive -Path $Archive -DestinationPath $Extract -Force
if (Test-Path $GodotAssets) { Remove-Item $GodotAssets -Recurse -Force }
New-Item -ItemType Directory -Force -Path $GodotAssets | Out-Null
$files = @(Get-ChildItem $Extract -Filter "*.glb" -Recurse)
if ($files.Count -eq 0) { throw "Aucun fichier GLB trouvé dans l'archive téléchargée." }
foreach ($file in $files) {
    $relative = $file.FullName.Substring($Extract.Length).TrimStart('\')
    $destination = Join-Path $GodotAssets $relative
    New-Item -ItemType Directory -Force -Path (Split-Path -Parent $destination) | Out-Null
    Copy-Item $file.FullName $destination -Force
}
$installed = @(Get-ChildItem $GodotAssets -Filter "*.glb" -Recurse)
Write-Host "$($installed.Count) fichier(s) GLB vérifiés et installés dans $GodotAssets"
Write-Host "Étape suivante : lancer Godot une fois pour importer les GLB."
