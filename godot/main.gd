extends Node3D

const KAIRO_MODEL := "res://assets/characters/Kairo/Virgil_43.glb"
const VARKHAN_MODEL := "res://assets/characters/Varkhan/Golden_3866.glb"

var status_label: Label
var animation_players: Array[AnimationPlayer] = []
var character_status: Dictionary = {}

func _ready() -> void:
    _build_stage()
    _build_ui()
    _load_character(KAIRO_MODEL, Vector3(-1.35, 0.0, 0.0), Color(0.10, 0.75, 1.0), "KAIRO")
    _load_character(VARKHAN_MODEL, Vector3(1.35, 0.0, 0.0), Color(1.0, 0.12, 0.06), "VARKHAN")
    _refresh_status()

func _build_stage() -> void:
    var world := WorldEnvironment.new()
    var env := Environment.new()
    env.background_mode = Environment.BG_COLOR
    env.background_color = Color(0.012, 0.018, 0.035)
    env.ambient_light_source = Environment.AMBIENT_SOURCE_COLOR
    env.ambient_light_color = Color(0.48, 0.52, 0.65)
    env.ambient_light_energy = 0.8
    world.environment = env
    add_child(world)

    var camera := Camera3D.new()
    camera.position = Vector3(0, 2.2, 8.5)
    camera.look_at(Vector3(0, 1.1, 0), Vector3.UP)
    camera.current = true
    add_child(camera)

    var key := DirectionalLight3D.new()
    key.rotation_degrees = Vector3(-35, -25, 0)
    key.light_energy = 1.4
    add_child(key)

    var floor_mesh := PlaneMesh.new()
    floor_mesh.size = Vector2(18, 18)
    var floor := MeshInstance3D.new()
    floor.mesh = floor_mesh
    var mat := StandardMaterial3D.new()
    mat.albedo_color = Color(0.035, 0.045, 0.07)
    mat.roughness = 0.82
    floor.material_override = mat
    floor.position.y = -0.03
    add_child(floor)

func _build_ui() -> void:
    var layer := CanvasLayer.new()
    add_child(layer)
    var panel := PanelContainer.new()
    panel.anchor_left = 0.04
    panel.anchor_right = 0.96
    panel.anchor_top = 0.02
    panel.anchor_bottom = 0.16
    layer.add_child(panel)
    var label := Label.new()
    label.name = "StatusLabel"
    label.text = "TITAN AI STUDIO | APERÇU 3D\nChargement des personnages et de leurs clips..."
    label.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
    label.vertical_alignment = VERTICAL_ALIGNMENT_CENTER
    label.autowrap_mode = TextServer.AUTOWRAP_WORD_SMART
    panel.add_child(label)
    status_label = label

func _load_character(path: String, position_3d: Vector3, aura: Color, character_name: String) -> void:
    if not ResourceLoader.exists(path):
        push_warning("%s absent : %s" % [character_name, path])
        _add_placeholder(position_3d, aura, character_name + " — MODÈLE À INSTALLER")
        character_status[character_name] = "modèle absent"
        return

    var packed := load(path) as PackedScene
    if packed == null:
        push_error("Le fichier GLB de %s n'a pas pu être importé." % character_name)
        character_status[character_name] = "erreur d'import"
        return

    var actor := packed.instantiate()
    actor.name = character_name + "Actor"
    actor.position = position_3d
    add_child(actor)
    _apply_aura(actor, aura)
    var clips := _play_available_animations(actor)
    var retargeted := _attach_external_animations(actor)
    character_status[character_name] = "%d clip(s) intégrés, %d clip(s) retargetés" % [clips, retargeted]

func _apply_aura(root: Node, aura: Color) -> void:
    var light := OmniLight3D.new()
    light.light_color = aura
    light.light_energy = 1.6
    light.omni_range = 4.0
    light.position = Vector3(0, 1.5, 0)
    root.add_child(light)

func _play_available_animations(root: Node) -> int:
    var players := root.find_children("*", "AnimationPlayer", true, false)
    var total_clips := 0
    for candidate in players:
        var player := candidate as AnimationPlayer
        if player == null:
            continue
        animation_players.append(player)
        var names := player.get_animation_list()
        total_clips += names.size()
        if names.is_empty():
            continue
        var selected := ""
        for clip in ["idle", "Idle", "Idle_01", "mixamo.com", "walk", "Walk", "run", "Run"]:
            if names.has(clip):
                selected = clip
                break
        if selected.is_empty():
            selected = names[0]
        var animation := player.get_animation(selected)
        if animation != null and animation.loop_mode == Animation.LOOP_NONE:
            animation.loop_mode = Animation.LOOP_LINEAR
        player.play(selected)
    return total_clips

func _attach_external_animations(actor: Node3D) -> int:
    var manifest_path := "res://assets/asset_manifest.json"
    if not FileAccess.file_exists(manifest_path):
        return 0
    var parsed = JSON.parse_string(FileAccess.get_file_as_string(manifest_path))
    if not parsed is Dictionary:
        return 0
    var assets: Array = parsed.get("assets", [])
    var total := 0
    var retarget_script = load("res://retarget_library.gd")
    if retarget_script == null:
        return 0
    for item in assets:
        if not item is Dictionary:
            continue
        var relative := str(item.get("file", ""))
        if not relative.begins_with("godot/assets/animations/") or not relative.ends_with(".glb"):
            continue
        var resource_path := "res://" + relative.trim_prefix("godot/")
        var packed := load(resource_path) as PackedScene
        if packed == null:
            continue
        var key := resource_path.get_file().get_basename().validate_filename()
        var result: Dictionary = retarget_script.attach_library(actor, packed, 0.75, key)
        if result.get("ok", false):
            total += int(result.get("clips", 0))
            var player: AnimationPlayer = result.get("player")
            if player != null and player.get_animation_list().is_empty() == false:
                var names := player.get_animation_list()
                var selected := ""
                for candidate in names:
                    var lowered := candidate.to_lower()
                    if lowered.contains("idle") or lowered.contains("walk") or lowered.contains("run"):
                        selected = candidate
                        break
                if selected.is_empty():
                    selected = names[0]
                if player.has_animation(selected):
                    player.play(selected)
    return total

func _refresh_status() -> void:
    if status_label == null:
        return
    var kairo := str(character_status.get("KAIRO", "en attente"))
    var varkhan := str(character_status.get("VARKHAN", "en attente"))
    status_label.text = "TITAN AI STUDIO | APERÇU 3D\nKaïro : %s   •   Varkhan : %s" % [kairo, varkhan]

func _add_placeholder(at: Vector3, tint: Color, message: String) -> void:
    var body := MeshInstance3D.new()
    var mesh := CapsuleMesh.new()
    mesh.radius = 0.48
    mesh.height = 1.9
    body.mesh = mesh
    var material := StandardMaterial3D.new()
    material.albedo_color = tint.darkened(0.55)
    material.emission_enabled = true
    material.emission = tint
    material.emission_energy_multiplier = 0.35
    body.material_override = material
    body.position = at + Vector3(0, 0.95, 0)
    add_child(body)
