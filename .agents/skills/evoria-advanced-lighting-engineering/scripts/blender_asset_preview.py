"""Prepare an editable EVORIA lighting preview in Blender. Does not export or render files."""

from __future__ import annotations

import argparse
from dataclasses import dataclass
import math
from pathlib import Path
from statistics import median
import sys

import bpy
from mathutils import Vector


SCENE_NAME = "EVORIA_PREVIEW"
RIG_NAME = "EVORIA_PREVIEW_LIGHTING"
PRESENTATION_ONLY = "evoria_presentation_only"
SOURCE_SCENE = "evoria_preview_source_scene"
OWNER = "evoria_preview_tool"
GEOMETRY_TYPES = {"MESH", "CURVE", "CURVES", "SURFACE", "FONT", "META", "VOLUME",
                  "POINTCLOUD", "GREASEPENCIL"}
UP = Vector((0, 0, 1))


@dataclass(frozen=True)
class Softbox:
    offset: tuple[float, float, float]
    size: tuple[float, float]
    power_at_unit_distance: float
    shadow: bool = True


@dataclass(frozen=True)
class Profile:
    key: Softbox
    fill: Softbox
    rim: Softbox
    hdri_strength: float
    hdri_rotation: float
    exposure: float = 0.0

    @property
    def lamps(self):
        return (("Key", self.key), ("Fill", self.fill), ("Rim", self.rim))


PROFILES = {
    "PREVIEW_STANDARD": Profile(
        Softbox((1.85, 1.52, 1.63), (2.24, 1.88), 37),
        Softbox((-1.55, 1.15, .55), (2.45, 1.94), 17, False),
        Softbox((-.55, -1.88, 1.49), (1.36, 1.85), 26),
        .47, 21),
    "PREVIEW_VEGETATION": Profile(
        Softbox((1.76, 1.48, 1.47), (2.18, 1.96), 31),
        Softbox((-1.65, 1.23, .62), (2.40, 2.26), 16, False),
        Softbox((-.65, -2.13, 1.08), (1.85, 2.39), 46),
        .45, 44),
    "PREVIEW_ROCKS": Profile(
        Softbox((2.02, .83, .55), (1.45, 1.19), 43),
        Softbox((-1.88, 1.22, 1.05), (2.37, 2.09), 13, False),
        Softbox((-.75, -1.75, 1.53), (1.52, 1.69), 24),
        .39, 67, -.10),
    "PREVIEW_SOIL": Profile(
        Softbox((.45, .68, 2.24), (3.40, 2.9), 42),
        Softbox((-1.63, -.68, .86), (1.43, 1.28), 41),
        Softbox((1.83, .55, .28), (.76, .68), 49),
        .36, 67, -.04),
    "PREVIEW_FLUIDS": Profile(
        Softbox((2.05, .69, 1.38), (1.17, 2.38), 33),
        Softbox((-1.98, 1.45, .80), (2.28, 1.93), 14, False),
        Softbox((-.73, -2.10, 1.09), (1.13, 2.67), 47),
        .47, 95, -.12),
    "PREVIEW_WATERFALL": Profile(
        Softbox((2.16, .45, 1.35), (.89, 2.82), 34),
        Softbox((-1.66, 1.48, .85), (2.16, 1.76), 17, False),
        Softbox((-.89, -1.62, 1.22), (1.13, 2.83), 40),
        .36, 108, -.13),
    "PREVIEW_MACRO": Profile(
        Softbox((1.39, 1.68, 1.72), (2.20, 1.90), 34),
        Softbox((-1.54, 1.11, .38), (1.95, 1.73), 16, False),
        Softbox((-.66, -1.62, 1.18), (1.30, 2.09), 25),
        .43, 36, -.05),
}
WATER_PROFILES = {"PREVIEW_FLUIDS", "PREVIEW_WATERFALL"}
SOIL_PROFILE = "PREVIEW_SOIL"
VIEWPORT_SHADING = {
    "WORK_FAST": "SOLID",
    "QUALITY_PREVIEW": "MATERIAL",
    # Blender reopens a saved rendered viewport in Solid mode.
    "HERO_INSPECTION": "MATERIAL",
}


def scene_is_preview(scene):
    return bool(scene.get(OWNER))


def is_presentation(data):
    name = data.name.casefold()
    return (bool(data.get(PRESENTATION_ONLY)) or name in {"studio", "preview", "presentation"}
            or name.startswith(("studio ", "studio_", "studio.", "preview_", "preview ",
                               "evoria_preview", "presentation_", "présentation ")))


def resolve_source(name=None):
    if name:
        scene = bpy.data.scenes.get(name)
        if scene is None or scene_is_preview(scene):
            raise ValueError(f"Sélectionner une scène source existante : {name}")
        return scene
    current = bpy.context.scene
    if not scene_is_preview(current):
        return current
    source = bpy.data.scenes.get(current.get(SOURCE_SCENE, ""))
    if source is None or scene_is_preview(source):
        raise ValueError("Scène source introuvable. Préciser --scene.")
    return source


def set_visibility(scene, view_layer, only_collection):
    def visit(layer_collection, within):
        collection = layer_collection.collection
        within = within or collection == only_collection
        if is_presentation(collection):
            layer_collection.exclude = True
        else:
            for child in layer_collection.children:
                visit(child, within)
            if only_collection and not within and len(layer_collection.children) == 0:
                layer_collection.exclude = True

    if only_collection:
        allowed = set(only_collection.all_objects)
    else:
        allowed = None
    visit(view_layer.layer_collection, False)
    view_layer.update()
    for obj in view_layer.objects:
        if (obj.type in {"LIGHT", "LIGHT_PROBE", "CAMERA"} or is_presentation(obj)
                or allowed is not None and obj not in allowed):
            obj.hide_set(True, view_layer=view_layer)
    view_layer.update()
    scene.camera = None


def inspect_geometry(view_layer):
    depsgraph = bpy.context.evaluated_depsgraph_get()
    lo = Vector((math.inf,) * 3)
    hi = Vector((-math.inf,) * 3)
    materials = set()
    objects = set()
    for instance in depsgraph.object_instances:
        evaluated = instance.object
        if evaluated.type not in GEOMETRY_TYPES or not instance.show_self:
            continue
        visible = instance.parent.original if instance.is_instance else evaluated.original
        if not visible.visible_get(view_layer=view_layer):
            continue
        if (evaluated.type == "MESH" and not evaluated.data.vertices
                or all(tuple(corner) == (-1.0, -1.0, -1.0) for corner in evaluated.bound_box)):
            continue
        for corner in evaluated.bound_box:
            point = instance.matrix_world @ Vector(corner)
            for axis in range(3):
                lo[axis] = min(lo[axis], point[axis])
                hi[axis] = max(hi[axis], point[axis])
        objects.add(evaluated.original)
        materials.update(slot.material for slot in evaluated.material_slots if slot.material)
    if not objects or not all(math.isfinite(v) for v in (*lo, *hi)):
        raise ValueError("Aucune géométrie visible et bornée dans la vue source. Vérifier la collection sélectionnée.")
    span = hi - lo
    if span.length < 1e-6:
        raise ValueError("L’étendue du modèle est trop petite pour cadrer une vue 3D.")
    return lo, hi, objects, materials


def material_properties(materials):
    samples = []
    transmissive = False
    for material in materials:
        shader_nodes = material.node_tree.nodes if material.node_tree else ()
        is_transmissive = any(node.type in {"BSDF_GLASS", "BSDF_REFRACTION", "VOLUME_ABSORPTION"}
                              for node in shader_nodes)
        colors = []
        for node in shader_nodes:
            if node.type != "BSDF_PRINCIPLED":
                continue
            weight = node.inputs.get("Transmission Weight")
            if weight and (weight.is_linked or weight.default_value > .25):
                is_transmissive = True
            color = node.inputs["Base Color"]
            if not color.is_linked:
                r, g, b = color.default_value[:3]
                colors.append(.2126 * r + .7152 * g + .0722 * b)
        if not is_transmissive:
            samples.extend(colors)
        transmissive |= is_transmissive
    return transmissive, median(samples) if samples else None


def automatic_profile(source, collection, objects, max_m, transmissive):
    candidates = [data for data in (collection, source) if data is not None]
    for data in candidates:
        name = data.get("evoria_preview_profile")
        if name in PROFILES:
            return name
    if any(data.get("evoria_soil_version") == 2 or str(data.get("profile_id", "")).startswith("SOIL-")
           for data in (*candidates, *objects)):
        return SOIL_PROFILE
    subject = " ".join(data.name.casefold() for data in (*candidates, *objects))
    if any(token in subject for token in ("waterfall", "cascade", "plunge pool")):
        return "PREVIEW_WATERFALL"
    if any(token in subject for token in ("tree_", "tree ", "flora", "foliage", "vegetation",
                                         "végétation", "feuillage", "feuille", "sapling")):
        return "PREVIEW_VEGETATION"
    if max_m <= .16:
        return "PREVIEW_MACRO"
    if any(token in subject for token in ("geo-", "geo_", "rocher", "rock_", "rock ",
                                         "boulder", "ground", "sol forestier")):
        return "PREVIEW_ROCKS"
    if transmissive or any(token in subject for token in ("wat-", "fluid", "water ", "eau ")):
        return "PREVIEW_FLUIDS"
    return "PREVIEW_STANDARD"


def framing_axes(scene, objects, profile, forward):
    if forward is not None:
        direction = Vector((forward[0], forward[1], 0))
    else:
        subject = max(objects, key=lambda o: (o.dimensions.length, o.name))
        direction = subject.matrix_world.to_quaternion() @ Vector((0, 1, 0))
        direction.z = 0
        if direction.length < 1e-6:
            direction = Vector((0, 1, 0))
        if profile in WATER_PROFILES:
            port = next((o for o in sorted(scene.objects, key=lambda o: o.name)
                         if o.get("flow_tangent_blender") is not None
                         and len(o["flow_tangent_blender"]) == 3), None)
            if port:
                direction = port.matrix_world.to_3x3() @ Vector(port["flow_tangent_blender"])
                direction.z = 0
    if not all(math.isfinite(v) for v in direction) or direction.length < 1e-6:
        raise ValueError("--forward doit définir une direction horizontale non nulle.")
    direction.normalize()
    return direction.cross(UP), direction


def load_environment(path):
    if path is None:
        default_dir = bpy.utils.system_resource("DATAFILES")
        path = Path(default_dir) / "studiolights" / "world" / "studio.exr"
        provenance = "Blender studio.exr · CC0 · Greg Zaal / Poly Haven"
    else:
        path = path.resolve()
        provenance = path.name
    if not path.is_file() or path.suffix.casefold() not in {".hdr", ".exr"}:
        raise ValueError(f"Environnement HDR ou EXR introuvable : {path}")
    match = next((im for im in bpy.data.images
                  if im.get(OWNER) and im.get("evoria_hdri_path") == str(path)), None)
    if match is not None and match.packed_file:
        return match
    image = bpy.data.images.load(str(path), check_existing=False)
    image.name = f"EVORIA Preview · {path.stem}"
    image.pack()
    image.filepath = "//" + path.name
    image[OWNER] = True
    image["evoria_hdri_path"] = str(path)
    image["evoria_hdri_provenance"] = provenance
    return image


def preview_world(image, profile, background, reflection_strength):
    world = bpy.data.worlds.new("EVORIA Preview · neutral background and HDR reflections")
    world[OWNER] = True
    world[PRESENTATION_ONLY] = True
    if world.node_tree is None:
        world.use_nodes = True
    world.probe_resolution = '256'
    world.sun_threshold = 0
    nodes = world.node_tree.nodes
    nodes.clear()
    link = world.node_tree.links.new
    coord = nodes.new("ShaderNodeTexCoord")
    coord.location = (-900, 80)
    mapping = nodes.new("ShaderNodeVectorRotate")
    mapping.location = (-690, 80)
    mapping.rotation_type = "Z_AXIS"
    mapping.inputs["Angle"].default_value = math.radians(profile.hdri_rotation)
    hdri = nodes.new("ShaderNodeTexEnvironment")
    hdri.location = (-435, 80)
    hdri.image = image
    # Keep a weak neutral diffuse floor in the dark parts of the studio panorama.
    reflect = nodes.new("ShaderNodeMixRGB")
    reflect.blend_type = "ADD"
    reflect.location = (-200, 190)
    reflect.inputs["Fac"].default_value = 1.0
    reflect.inputs["Color2"].default_value = (.085, .085, .085, 1)
    env = nodes.new("ShaderNodeBackground")
    env.location = (40, 190)
    env.label = "Reflets et lumière indirecte"
    env.inputs["Strength"].default_value = (profile.hdri_strength if reflection_strength is None
                                             else reflection_strength)
    backdrop = nodes.new("ShaderNodeBackground")
    backdrop.location = (40, -65)
    backdrop.label = "Fond visible neutre"
    backdrop.inputs["Color"].default_value = (background, background, background, 1)
    rays = nodes.new("ShaderNodeLightPath")
    rays.location = (-465, 340)
    mix = nodes.new("ShaderNodeMixShader")
    mix.location = (270, 100)
    output = nodes.new("ShaderNodeOutputWorld")
    output.location = (485, 100)
    link(coord.outputs["Generated"], mapping.inputs["Vector"])
    link(mapping.outputs["Vector"], hdri.inputs["Vector"])
    link(hdri.outputs["Color"], reflect.inputs["Color1"])
    link(reflect.outputs[0], env.inputs["Color"])
    link(rays.outputs["Is Camera Ray"], mix.inputs[0])
    link(env.outputs[0], mix.inputs[1])
    link(backdrop.outputs[0], mix.inputs[2])
    link(mix.outputs[0], output.inputs["Surface"])
    return world


def create_softbox(collection, name, spec, center, radius, right, forward, shadow):
    data = bpy.data.lights.new(f"EVORIA Preview · {name}", type="AREA")
    data[OWNER] = True
    data.shape = "RECTANGLE"
    data.size, data.size_y = (radius * size for size in spec.size)
    data.normalize = True
    data.color = (1, 1, 1)
    data.use_shadow = shadow
    data.use_shadow_jitter = True
    x, y, z = spec.offset
    offset = radius * (x * right + y * forward + z * UP)
    data.energy = spec.power_at_unit_distance * offset.length_squared
    lamp = bpy.data.objects.new(data.name, data)
    lamp[PRESENTATION_ONLY] = True
    lamp[OWNER] = True
    collection.objects.link(lamp)
    lamp.location = center + offset
    lamp.rotation_euler = (-offset).to_track_quat("-Z", "Y").to_euler()
    return lamp


def create_ground(collection, center, bottom, radius):
    span = radius * 2.2
    mesh = bpy.data.meshes.new("EVORIA Preview · ground mesh")
    mesh[OWNER] = True
    mesh.from_pydata([(-span, -span, 0), (span, -span, 0), (span, span, 0), (-span, span, 0)],
                     [], [(0, 1, 2, 3)])
    mesh.update()
    mat = bpy.data.materials.new("EVORIA Preview · matte white ground")
    mat[OWNER] = True
    if mat.node_tree is None:
        mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (.78, .78, .78, 1)
    bsdf.inputs["Roughness"].default_value = .88
    mesh.materials.append(mat)
    ground = bpy.data.objects.new("EVORIA Preview · Ground", mesh)
    ground[PRESENTATION_ONLY] = True
    ground[OWNER] = True
    collection.objects.link(ground)
    ground.location = (center.x, center.y, bottom - radius * .002)


def configure_engine(scene, transparent, quality, exposure):
    interactive = quality == "interactive"
    scene.render.engine = "BLENDER_EEVEE"
    scene.render.film_transparent = False
    scene.render.preview_pixel_size = "1"
    scene.sync_mode = "FRAME_DROP"
    scene.view_settings.view_transform = "AgX"
    scene.view_settings.look = "AgX - Medium Low Contrast"
    scene.view_settings.exposure = exposure
    scene.view_settings.gamma = 1.0
    eevee = scene.eevee
    eevee.taa_samples = 14 if interactive else 40
    eevee.use_taa_reprojection = True
    eevee.use_shadow_jitter_viewport = not interactive or not transparent
    eevee.shadow_pool_size = "256"
    eevee.shadow_resolution_scale = .65 if interactive else 1.0
    eevee.shadow_ray_count = 1
    eevee.shadow_step_count = 3 if interactive else 5
    eevee.use_volumetric_shadows = False
    eevee.volumetric_tile_size = "16" if interactive else "8"
    eevee.volumetric_samples = 12 if interactive else 56
    eevee.volumetric_ray_depth = 4 if interactive else 16
    eevee.use_raytracing = transparent
    eevee.ray_tracing_method = "SCREEN"
    ray = eevee.ray_tracing_options
    ray.resolution_scale = "4" if interactive else "2"
    ray.trace_max_roughness = .22 if interactive else .50
    ray.screen_trace_quality = .14 if interactive else .55
    ray.denoise_bilateral = not interactive
    if hasattr(scene, "cycles"):
        scene.cycles.preview_samples = 24
        scene.cycles.use_preview_denoising = True


def configure_view(window, center, radius, right, forward, profile, shading="MATERIAL"):
    high = .46 if profile in WATER_PROFILES else .52
    eye = .78 * right + .86 * forward + high * UP
    rotation = (-eye).to_track_quat("-Z", "Y")
    for area in window.screen.areas:
        if area.type != "VIEW_3D":
            continue
        view = area.spaces.active
        view.clip_start = max(radius * .002, .00001)
        view.clip_end = max(radius * 65, 2)
        view.overlay.show_overlays = False
        view.shading.type = shading
        view.shading.use_scene_lights_render = True
        view.shading.use_scene_world_render = True
        view.shading.use_scene_lights = True
        view.shading.use_scene_world = True
        view.shading.color_type = "MATERIAL"
        view.region_3d.view_rotation = rotation
        view.region_3d.view_location = center
        view.region_3d.view_distance = radius * 2.7
        view.region_3d.view_perspective = "ORTHO"


def remove_previous(preview, rig, source):
    if preview and (not scene_is_preview(preview) or preview.get(SOURCE_SCENE) != source.name):
        raise ValueError(f"Le nom de scène {SCENE_NAME} est déjà utilisé.")
    if rig and (not rig.get(OWNER) or preview is None or preview.collection.children.get(rig.name) != rig):
        raise ValueError(f"Le nom de collection {RIG_NAME} est déjà utilisé.")
    if rig and (rig.children or any(not obj.get(OWNER) for obj in rig.objects)
                or rig.users > 1 or any(len(obj.users_collection) != 1 for obj in rig.objects)):
        raise ValueError("Des données non générées ou partagées utilisent la collection d’aperçu.")
    if preview:
        bpy.data.scenes.remove(preview)
    if rig:
        for obj in list(rig.objects):
            bpy.data.objects.remove(obj, do_unlink=True)
        bpy.data.collections.remove(rig)
    for datablocks in (bpy.data.lights, bpy.data.cameras, bpy.data.meshes, bpy.data.materials, bpy.data.worlds, bpy.data.images):
        for data in list(datablocks):
            if data.get(OWNER) and data.users == 0:
                datablocks.remove(data)


def soil_camera(rig, name, eye, target, metre, lens):
    camera = bpy.data.cameras.new(name)
    camera[OWNER] = True
    camera.lens = lens
    camera.clip_start = .0008 / metre
    camera.clip_end = 200 / metre
    camera.dof.use_dof = False
    obj = bpy.data.objects.new(camera.name, camera)
    obj[OWNER] = True
    obj[PRESENTATION_ONLY] = True
    rig.objects.link(obj)
    obj.location = eye
    obj.rotation_euler = (target - eye).to_track_quat("-Z", "Y").to_euler()
    return obj


def setup_soil_review(window, preview, subject_layer, rig, lamps, subject, soil_collection,
                      focus_m, eye_height_m, forward, low, high):
    solo = soil_collection if soil_collection is not None else subject
    layers = {}
    for title, light in (("Sol · Diffus", "Key"), ("Sol · Latéral", "Fill"), ("Sol · Rasant", "Rim")):
        layer = preview.view_layers.new(title)
        set_visibility(preview, layer, solo)
        layer.layer_collection.children[rig.name].exclude = False
        layer.update()
        for key, lamp in lamps.items():
            lamp.hide_set(key != light, view_layer=layer)
        layers[title] = layer
    cover = soil_collection is not None and soil_collection != subject
    if cover:
        subject_layer.name = "Ensemble · Latéral"
        for key, lamp in lamps.items():
            lamp.hide_set(key != "Fill", view_layer=subject_layer)

    diffuse = layers["Sol · Diffus"]
    window.view_layer = diffuse
    depsgraph = bpy.context.evaluated_depsgraph_get()
    metre = preview.unit_settings.scale_length
    span = high - low
    reach = max(1.0 / metre, span.z * 2)
    ceiling = high.z + reach * .5

    def ground_hit(x, y):
        hit, point, normal, *_ = preview.ray_cast(depsgraph, (x, y, ceiling), -UP, distance=reach + span.z)
        return point if hit and normal.z > .10 else None

    if focus_m is not None:
        focus = Vector(focus_m) / metre
    else:
        centre = (low + high) * .5
        focus = next((point for i, j in ((0, 0), (.22, 0), (-.22, 0), (0, .22), (0, -.22),
                                         (.22, .22), (-.22, -.22))
                      if (point := ground_hit(centre.x + i * span.x, centre.y + j * span.y)) is not None), None)
        if focus is None:
            raise ValueError("Surface de revue introuvable. Indiquer un point au sol avec --soil-focus.")

    offset = max(.025 / metre, min(.19 / metre, .23 * max(span.x, span.y)))

    def eye_over_ground(distance, height):
        for side in (1, -1):
            candidate = focus + side * distance * forward
            base = ground_hit(candidate.x, candidate.y)
            if base is not None:
                return base + height / metre * UP
        return focus + height / metre * UP

    macro = soil_camera(rig, "Soil · Macro", eye_over_ground(offset, eye_height_m), focus, metre, 48)
    human = soil_camera(rig, "Soil · Human height",
                        eye_over_ground(max(offset, min(2.4 / metre, .32 * max(span.x, span.y))), 1.68),
                        focus, metre, 39)
    active = human if cover else macro
    window.view_layer = subject_layer if cover else diffuse
    preview.camera = active
    preview["evoria_soil_focus_m"] = tuple(focus * metre)
    preview["evoria_soil_macro_eye_height_m"] = eye_height_m
    for area in window.screen.areas:
        if area.type != "VIEW_3D":
            continue
        view = area.spaces.active
        view.clip_start = active.data.clip_start
        view.clip_end = active.data.clip_end
        view.lens = active.data.lens
        view.region_3d.view_location = focus
        view.region_3d.view_distance = (active.location - focus).length
        view.region_3d.view_rotation = active.rotation_euler.to_quaternion()
        view.region_3d.view_perspective = "PERSP"
    preview.eevee.use_shadow_jitter_viewport = True


def configure_preview(source, profile="AUTO", collection=None, frame=None, hdri=None,
                      background=.62, reflection_strength=None, exposure=None,
                      quality="interactive", ground=False, forward=None,
                      soil_collection=None, soil_focus=None, soil_eye_height=None,
                      viewport_profile="QUALITY_PREVIEW"):
    """Create the preview scene and activate it in the current Blender window."""
    if viewport_profile not in VIEWPORT_SHADING:
        raise ValueError(f"Mode de viewport EVORIA inconnu : {viewport_profile}")
    hero = viewport_profile == "HERO_INSPECTION"
    if hero:
        quality = "detail"
    if scene_is_preview(source):
        raise ValueError("La configuration attend la scène source.")
    window = bpy.context.window
    if window is None:
        raise RuntimeError("Blender doit fournir un espace de travail pour enregistrer la vue d’ouverture.")
    if soil_collection is not None or soil_focus is not None or soil_eye_height is not None:
        if profile not in {"AUTO", SOIL_PROFILE}:
            raise ValueError("Les réglages de sol demandent PREVIEW_SOIL.")
        profile = SOIL_PROFILE
    if soil_collection is not None and (soil_collection not in source.collection.children_recursive
                                       or is_presentation(soil_collection)):
        raise ValueError("La collection de sol doit appartenir à la source.")
    if collection is not None and soil_collection is not None and soil_collection != collection:
        if soil_collection not in collection.children_recursive:
            raise ValueError("La collection de sol doit se trouver dans le sujet sélectionné.")
    if soil_focus is not None and (len(soil_focus) != 3 or not all(map(math.isfinite, soil_focus))):
        raise ValueError("Le point de revue doit contenir trois coordonnées finies.")
    soil_eye_height = .12 if soil_eye_height is None else soil_eye_height
    if not .05 <= soil_eye_height <= .20:
        raise ValueError("La hauteur de revue du sol doit être comprise entre 0,05 et 0,20 m.")
    window.scene = source
    previous = bpy.data.scenes.get(SCENE_NAME)
    previous_rig = bpy.data.collections.get(RIG_NAME)
    expected_layer = window.view_layer.name
    if bpy.ops.scene.new(type="LINK_COPY") != {"FINISHED"}:
        raise RuntimeError("Blender n’a pas créé la scène d’aperçu liée.")
    preview = window.scene
    preview[OWNER] = True
    preview[SOURCE_SCENE] = source.name
    preview[PRESENTATION_ONLY] = True
    if hero:
        preview.render.use_simplify = False
    layer = preview.view_layers.get(expected_layer) or preview.view_layers[0]
    window.view_layer = layer
    for preview_layer in preview.view_layers:
        set_visibility(preview, preview_layer, collection)
    preview.frame_set(preview.frame_current if frame is None else frame)
    low, high, objects, materials = inspect_geometry(layer)
    transparent, albedo = material_properties(materials)
    extent = high - low
    size_m = max(extent) * source.unit_settings.scale_length
    if profile == "AUTO":
        profile = automatic_profile(source, collection, objects, size_m, transparent)
    settings = PROFILES[profile]
    right, forward_axis = framing_axes(preview, objects, profile, forward)
    correction = 0 if albedo is None else max(-.7, min(.65, .42 * math.log2(.26 / max(albedo, .025))))
    if exposure is None:
        exposure = settings.exposure + correction
    remove_previous(previous, previous_rig, source)
    preview.name = SCENE_NAME
    rig = bpy.data.collections.new(RIG_NAME)
    rig[OWNER] = True
    rig[PRESENTATION_ONLY] = True
    preview.collection.children.link(rig)
    center = (low + high) * .5
    radius = extent.length * .5
    lamps = {}
    for name, spec in settings.lamps:
        casts_shadow = spec.shadow and (quality == "detail" or profile not in WATER_PROFILES or name == "Key")
        lamps[name] = create_softbox(rig, name, spec, center, radius, right, forward_axis, casts_shadow)
    if ground and profile != SOIL_PROFILE:
        create_ground(rig, center, low.z, radius)
    image = load_environment(hdri)
    preview.world = preview_world(image, settings, background, reflection_strength)
    configure_engine(preview, transparent or profile in WATER_PROFILES, quality, exposure)
    configure_view(window, center, radius, right, forward_axis, profile, VIEWPORT_SHADING[viewport_profile])
    if profile == SOIL_PROFILE:
        setup_soil_review(window, preview, layer, rig, lamps, collection, soil_collection,
                          soil_focus, soil_eye_height, forward_axis, low, high)
    preview["evoria_preview_profile"] = profile
    preview["evoria_preview_quality"] = quality
    preview["evoria_viewport_profile"] = viewport_profile
    preview["evoria_preview_size_m"] = size_m
    preview["evoria_preview_exposure_ev"] = exposure
    preview["evoria_preview_hdri"] = image["evoria_hdri_provenance"]
    print(f"{profile} · {size_m:.3f} m · {exposure:+.2f} EV · {quality}", flush=True)
    return preview


def main(args):
    parser = argparse.ArgumentParser(description=__doc__)
    destination = parser.add_mutually_exclusive_group(required=True)
    destination.add_argument("--output", type=Path, help="Nouveau fichier .blend avec un chemin explicite")
    destination.add_argument("--ready-category", help="Catégorie de la bibliothèque centrale")
    parser.add_argument("--ready-name", help="Nom .blend stable avec --ready-category")
    parser.add_argument("--scene", help="Nom de la scène source")
    parser.add_argument("--collection", help="Collection du sujet si la scène contient plusieurs assets")
    parser.add_argument("--profile", default="AUTO", choices=("AUTO", *PROFILES))
    parser.add_argument("--quality", choices=("interactive", "detail"), default="interactive")
    parser.add_argument("--viewport-profile", choices=VIEWPORT_SHADING, default="QUALITY_PREVIEW",
                        help="Mode de la vue 3D à l’ouverture. HERO_INSPECTION utilise le réglage detail.")
    parser.add_argument("--frame", type=int)
    parser.add_argument("--forward", nargs=2, metavar=("X", "Y"), type=float)
    parser.add_argument("--ground", action="store_true")
    parser.add_argument("--soil-collection", help="Collection du sol nu dans le sujet")
    parser.add_argument("--soil-focus", type=float, nargs=3, metavar=("X", "Y", "Z"),
                        help="Point de revue en mètres dans le repère monde")
    parser.add_argument("--soil-eye-height", type=float, help="Hauteur macro de 0,05 à 0,20 m")
    parser.add_argument("--hdri", type=Path)
    parser.add_argument("--background", type=float, default=.62)
    parser.add_argument("--reflection-strength", type=float)
    parser.add_argument("--exposure", type=float, help="Remplacement de l’exposition automatique en EV")
    options = parser.parse_args(args)
    if options.ready_name and not options.ready_category:
        parser.error("--ready-name demande --ready-category.")
    if options.ready_category:
        tools_dir = Path(__file__).resolve().parents[4] / "Tools" / "Blender"
        sys.path.insert(0, str(tools_dir))
        from evoria_asset_output import ready_path

        try:
            output = ready_path(options.ready_category, options.ready_name or Path(bpy.data.filepath).name)
        except ValueError as error:
            parser.error(str(error))
    else:
        output = options.output.resolve()
    if output.suffix.casefold() != ".blend" or output.exists():
        parser.error("La destination doit désigner un nouveau fichier .blend.")
    if not options.ready_category and not output.parent.is_dir():
        parser.error("--output doit désigner un dossier existant.")
    if not 0 <= options.background <= 1:
        parser.error("--background doit appartenir à [0, 1] en espace linéaire.")
    if options.reflection_strength is not None and (not math.isfinite(options.reflection_strength)
                                                    or options.reflection_strength < 0):
        parser.error("--reflection-strength doit être positif ou nul.")
    if options.exposure is not None and not math.isfinite(options.exposure):
        parser.error("--exposure doit être fini.")
    source = resolve_source(options.scene)
    collection = bpy.data.collections.get(options.collection) if options.collection else None
    if options.collection and (collection is None or
            source.collection.children_recursive.count(collection) != 1 or is_presentation(collection)):
        parser.error("--collection doit appartenir à la scène source et contenir le sujet.")
    soil_collection = bpy.data.collections.get(options.soil_collection) if options.soil_collection else None
    if options.soil_collection and soil_collection is None:
        parser.error("--soil-collection doit désigner une collection du sujet.")
    configure_preview(
        source, profile=options.profile, collection=collection, frame=options.frame,
        hdri=options.hdri, background=options.background,
        reflection_strength=options.reflection_strength, exposure=options.exposure,
        quality=options.quality, ground=options.ground, forward=options.forward,
        soil_collection=soil_collection, soil_focus=options.soil_focus, soil_eye_height=options.soil_eye_height,
        viewport_profile=options.viewport_profile,
    )
    if output.exists():
        raise FileExistsError(output)
    if options.ready_category:
        output.parent.mkdir(parents=True, exist_ok=True)
    preferences = bpy.context.preferences.filepaths
    thumbnail = preferences.file_preview_type
    try:
        preferences.file_preview_type = "NONE"
        bpy.ops.wm.save_as_mainfile(filepath=str(output), compress=True)
    finally:
        preferences.file_preview_type = thumbnail


if __name__ == "__main__":
    main(sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else [])
