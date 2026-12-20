Add-Type -AssemblyName System.Windows.Forms
$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $MyInvocation.MyCommand.Path
$Downloads = Join-Path $env:USERPROFILE "Downloads"
if (-not (Test-Path $Downloads)) { $Downloads = Join-Path $env:USERPROFILE "Téléchargements" }
$SourceFolder = Join-Path $Downloads "anime\glb"
$Targets = @(
    @{ Label = "Virgil #43 (Kaïro)"; Folder = "godot/assets/characters/Kairo"; Name = "Virgil_43.glb"; Tokens = @("virgil", "43") },
    @{ Label = "Golden #3866 (Varkhan)"; Folder = "godot/assets/characters/Varkhan"; Name = "Golden_3866.glb"; Tokens = @("golden", "3866") }
)
foreach ($target in $Targets) {
    $source = $null
    if (Test-Path $SourceFolder) {
        $matches = @(Get-ChildItem -Path $SourceFolder -Filter "*.glb" -File | Where-Object {
            $stem = $_.BaseName.ToLowerInvariant()
            ($target.Tokens | Where-Object { $stem.Contains($_) }).Count -eq $target.Tokens.Count
        })
        if ($matches.Count -eq 1) { $source = $matches[0].FullName }
    }
    if (-not $source) {
        $dialog = New-Object System.Windows.Forms.OpenFileDialog
        $dialog.Title = "Sélectionne le fichier GLB de $($target.Label) dans $SourceFolder"
        $dialog.Filter = "Modèles glTF binaires (*.glb)|*.glb"
        $dialog.InitialDirectory = if (Test-Path $SourceFolder) { $SourceFolder } else { $Downloads }
        $dialog.Multiselect = $false
        if ($dialog.ShowDialog() -ne [System.Windows.Forms.DialogResult]::OK) {
            throw "Sélection annulée pour $($target.Label). Aucun modèle suivant ne sera copié."
        }
        $source = $dialog.FileName
    }
    $destinationFolder = Join-Path $Root $target.Folder
    New-Item -ItemType Directory -Force -Path $destinationFolder | Out-Null
    $destination = Join-Path $destinationFolder $target.Name
    Copy-Item $source $destination -Force
    Write-Host "$($target.Label) installé depuis $source vers $destination"
}
Write-Host "Modèles copiés. Lance launch_godot.bat pour les importer."
