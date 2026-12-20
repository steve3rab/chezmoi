extends RefCounted
class_name TitanRetarget

# Retargeting conservateur : seuls les os dont les noms humanoïdes correspondent
# sans ambiguïté sont transférés. Pas de correspondance devinée.
static func attach_library(actor: Node3D, source_scene: PackedScene, minimum_coverage: float = 0.75, library_key: String = "kinemiq") -> Dictionary:
    var source_root := source_scene.instantiate()
    var source_skeleton := _find_skeleton(source_root)
    var target_skeleton := _find_skeleton(actor)
    if source_skeleton == null or target_skeleton == null:
        source_root.free()
        return {"ok": false, "reason": "Squelette source ou cible absent."}

    var source_bones := {}
    for i in range(source_skeleton.get_bone_count()):
        source_bones[source_skeleton.get_bone_name(i)] = i
    var mapping := {}
    for i in range(target_skeleton.get_bone_count()):
        var target_name := target_skeleton.get_bone_name(i)
        if source_bones.has(target_name):
            mapping[target_name] = target_name

    var coverage := float(mapping.size()) / maxf(1.0, float(target_skeleton.get_bone_count()))
    if coverage < minimum_coverage:
        source_root.free()
        return {"ok": false, "reason": "Correspondance os insuffisante : %.0f%% (seuil %.0f%%)." % [coverage * 100.0, minimum_coverage * 100.0],
            "matched_bones": mapping.size(), "target_bones": target_skeleton.get_bone_count()}

    var source_players := source_root.find_children("*", "AnimationPlayer", true, false)
    if source_players.is_empty():
        source_root.free()
        return {"ok": false, "reason": "Aucun AnimationPlayer dans le GLB source."}
    var source_player := source_players[0] as AnimationPlayer
    var player := actor.get_node_or_null("TitanRetargetPlayer") as AnimationPlayer
    if player == null:
        player = AnimationPlayer.new()
        player.name = "TitanRetargetPlayer"
        actor.add_child(player)
    player.root_node = NodePath(".")
    var library := AnimationLibrary.new()
    var copied := 0
    var rejected := []
    for clip_name in source_player.get_animation_list():
        if clip_name == "RESET" or clip_name == "RESET/RESET":
            continue
        var source_animation := source_player.get_animation(clip_name)
        if source_animation == null:
            continue
        var animation := source_animation.duplicate(true) as Animation
        var valid_tracks := 0
        for track_index in range(animation.get_track_count()):
            var old_path := str(animation.track_get_path(track_index))
            var separator := old_path.rfind(":")
            if separator < 0:
                animation.track_set_enabled(track_index, false)
                continue
            var source_bone := old_path.substr(separator + 1)
            if not mapping.has(source_bone):
                animation.track_set_enabled(track_index, false)
                continue
            var target_bone := mapping[source_bone]
            var skeleton_path := str(actor.get_path_to(target_skeleton))
            var new_path := NodePath(skeleton_path + ":" + target_bone)
            animation.track_set_path(track_index, new_path)
            valid_tracks += 1
        if valid_tracks == 0:
            rejected.append(clip_name)
            continue
        var safe_name := clip_name.replace("/", "_")
        var error := library.add_animation(safe_name, animation)
        if error == OK:
            copied += 1
    player.add_animation_library(library_key, library)
    source_root.free()
    return {"ok": copied > 0, "clips": copied, "matched_bones": mapping.size(),
        "target_bones": target_skeleton.get_bone_count(), "coverage": coverage,
        "player": player, "rejected": rejected}

static func _find_skeleton(node: Node) -> Skeleton3D:
    if node is Skeleton3D:
        return node as Skeleton3D
    for child in node.get_children():
        var result := _find_skeleton(child)
        if result != null:
            return result
    return null
