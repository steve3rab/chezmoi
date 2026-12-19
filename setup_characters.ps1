Add-Type -AssemblyName System.Windows.Forms
$ErrorActionPreference = "Stop"
$Root = Split-Path -Parent $MyInvocation.MyCommand.Path
$Targets = @(
    @{ Label = "Virgil #43 (Kaïro)"; Folder = "godot/assets/characters/Kairo"; Name = "Virgil_43.glb" },
    @{ Label = "Itzel #5459 (Varkhan)"; Folder = "godot/assets/characters/Varkhan"; Name = "Itzel_5459.glb" }
)
foreach ($target in $Targets) {
    $dialog = New-Object System.Windows.Forms.OpenFileDialog
    $dialog.Title = "Sélectionne le fichier GLB de " + $target.Label
    $dialog.Filter = "Modèles glTF binaires (*.glb)|*.glb"
    $dialog.Multiselect = $false
    if ($dialog.ShowDialog() -ne [System.Windows.Forms.DialogResult]::OK) {
        throw "Sélection annulée pour $($target.Label). Aucun modèle suivant ne sera copié."
    }
    $destinationFolder = Join-Path $Root $target.Folder
    New-Item -ItemType Directory -Force -Path $destinationFolder | Out-Null
    $destination = Join-Path $destinationFolder $target.Name
    Copy-Item $dialog.FileName $destination -Force
    Write-Host "$($target.Label) installé : $destination"
}
Write-Host "Modèles copiés. Lance launch_godot.bat pour les importer."
