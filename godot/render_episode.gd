extends SceneTree

const MAIN_SCENE := "res://main.tscn"
const SHOT_COUNT := 6
const FPS := 24

var output_dir := ""
var seconds_per_shot := 3.0
var frame_index := 0

func _initialize() -> void:
    var args := OS.get_cmdline_user_args()
    for i in range(args.size()):
        if args[i] == "--output" and i + 1 < args.size():
            output_dir = args[i + 1]
        elif args[i] == "--seconds-per-shot" and i + 1 < args.size():
            seconds_per_shot = maxf(1.0, float(args[i + 1]))
    call_deferred("_render_episode")

func _render_episode() -> void:
    if output_dir.is_empty():
        push_error("Argument --output obligatoire.")
        quit(2)
        return
    DirAccess.make_dir_recursive_absolute(output_dir)
    var packed := load(MAIN_SCENE) as PackedScene
    if packed == null:
        push_error("Scène principale introuvable.")
        quit(2)
        return

    var stage := packed.instantiate()
    root.add_child(stage)
    await process_frame
    await process_frame

    if not _both_actors_animated(stage):
        push_error("Aucune animation retargetée ne joue sur les avatars. Export annulé pour éviter un épisode figé.")
        quit(4)
        return

    var camera := _find_camera(stage)
    if camera == null:
        push_error("Caméra 3D introuvable dans la scène.")
        quit(2)
        return

    var actor_nodes := stage.find_children("*", "Node3D", true, false)
    var cameras := [
        Vector3(0.0, 2.2, 8.5),
        Vector3(-2.8, 2.0, 7.0),
        Vector3(2.8, 2.0, 7.0),
        Vector3(0.0, 3.0, 6.2),
        Vector3(0.0, 1.6, 5.2),
        Vector3(0.0, 2.3, 8.0)
    ]
    var targets := [
        Vector3(0, 1.1, 0), Vector3(-1.0, 1.2, 0), Vector3(1.0, 1.2, 0),
        Vector3(0, 1.1, 0), Vector3(0, 1.0, 0), Vector3(0, 1.1, 0)
    ]

    for shot in range(SHOT_COUNT):
        camera.position = cameras[shot]
        camera.look_at(targets[shot], Vector3.UP)
        for frame in range(int(seconds_per_shot * FPS)):
            await process_frame
            var image := root.get_viewport().get_texture().get_image()
            if image.is_empty():
                push_error("Capture de viewport vide. Lance Godot avec son rendu graphique actif.")
                quit(3)
                return
            var file_path := output_dir.path_join("frame_%05d.png" % frame_index)
            var error := image.save_png(file_path)
            if error != OK:
                push_error("Impossible d'enregistrer : " + file_path)
                quit(3)
                return
            frame_index += 1
            await create_timer(1.0 / float(FPS)).timeout

    print("Rendu terminé : %d images dans %s" % [frame_index, output_dir])
    quit(0)

func _find_camera(node: Node) -> Camera3D:
    if node is Camera3D:
        return node as Camera3D
    for child in node.get_children():
        var found := _find_camera(child)
        if found != null:
            return found
    return null

func _has_playing_retarget(node: Node) -> bool:
    if node is AnimationPlayer:
        var player := node as AnimationPlayer
        if player.name == "TitanRetargetPlayer" and player.is_playing():
            return true
    for child in node.get_children():
        if _has_playing_retarget(child):
            return true
    return false

func _both_actors_animated(stage: Node) -> bool:
    var kairo := stage.find_child("KAIROActor", true, false)
    var varkhan := stage.find_child("VARKHANActor", true, false)
    return kairo != null and varkhan != null and _has_playing_retarget(kairo) and _has_playing_retarget(varkhan)
