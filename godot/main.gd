extends Node3D

# Godot loads GLB/glTF directly; Blender is not required.
const KAIRO_MODEL := "res://assets/characters/Kairo/Virgil_43.glb"
const VARKHAN_MODEL := "res://assets/characters/Varkhan/Itzel_5459.glb"

var status_label: Label
var animation_players: Array[AnimationPlayer] = []

func _ready() -> void:
    _build_stage()
    _build_ui()
    _load_character(KAIRO_MODEL, Vector3(-1.35, 0.0, 0.0), Color(0.10, 0.75, 1.0), "KAIRO")
    _load_character(VARKHAN_MODEL, Vector3(1.35, 0.0, 0.0), Color(1.0, 0.12, 0.06), "VARKHAN")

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
    panel.anchor_bottom = 0.11
    layer.add_child(panel)
    var label := Label.new()
    label.text = "TITAN AI STUDIO  |  MOTEUR 3D LOCAL GODOT\nKaïro : foudre cyan   •   Varkhan : flammes cramoisies"
    label.horizontal_alignment = HORIZONTAL_ALIGNMENT_CENTER
    label.vertical_alignment = VERTICAL_ALIGNMENT_CENTER
    panel.add_child(label)

func _load_character(path: String, position_3d: Vector3, aura: Color, character_name: String) -> void:
    if not ResourceLoader.exists(path):
        push_warning("%s absent : télécharge le modèle et place-le ici : %s" % [character_name, path])
        _add_placeholder(position_3d, aura, character_name + " — MODÈLE À INSTALLER")
        return

    var packed := load(path) as PackedScene
    if packed == null:
        push_error("Le fichier GLB de %s n'a pas pu être importé." % character_name)
        return

    var actor := packed.instantiate()
    actor.position = position_3d
    actor.scale = Vector3.ONE * 1.0
    add_child(actor)
    _apply_aura(actor, aura)
    _play_first_animation(actor)

func _apply_aura(root: Node, aura: Color) -> void:
    var light := OmniLight3D.new()
    light.light_color = aura
    light.light_energy = 1.6
    light.omni_range = 4.0
    light.position = Vector3(0, 1.5, 0)
    root.add_child(light)

func _play_first_animation(root: Node) -> void:
    var players := root.find_children("*", "AnimationPlayer", true, false)
    for candidate in players:
        var player := candidate as AnimationPlayer
        if player == null:
            continue
        animation_players.append(player)
        var names := player.get_animation_list()
        if names.size() > 0:
            var preferred := ""
            for clip in ["idle", "Idle", "Idle_01", "walk", "Walk", "run", "Run"]:
                if names.has(clip):
                    preferred = clip
                    break
            if preferred == "":
                preferred = names[0]
            var animation := player.get_animation(preferred)
            if animation != null:
                animation.loop_mode = Animation.LOOP_LINEAR
            player.play(preferred)
        break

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
