"""Fused mature wood, narrow continuations and simple collision proxies."""

import math
from dataclasses import replace

import bmesh
import bpy

from banyan_rig import BoundMesh, FIXED, project_bindings, skin
from oak_geometry import MeshData, apply, copy_mesh, transferred_projection, tube


def weighted_tube(data, node, skeleton, sides, step, axis=None):
    axis = axis or node.axis
    start = len(data.vertices)
    tube(data, axis, sides, step=step)
    rows = list(range(0, len(axis.points) - 1, step)) + [len(axis.points) - 1]
    base = node.axis.lengths[-1]
    colors = data.colors
    for row, index in enumerate(rows):
        t = axis.lengths[index] / base
        weights = skeleton.weight(node, t)
        data.bindings.extend([weights] * sides)
        if node.kind == "aerial":
            c = (t, .88, axis.phase, t**1.4)
        elif weights == ((FIXED, 1.),):
            c = (0., 0., axis.phase, 0.)
        else:
            c = (min(1., max(0., axis.points[index].z / 20)), node.flexion, axis.phase, .09)
        colors[start + row * sides:start + (row + 1) * sides] = [c] * sides
    data.bindings.extend((data.bindings[start], data.bindings[-1]))
    colors[-2:] = [colors[start], colors[start + (len(rows) - 1) * sides]]


def keep_connected_shell(obj):
    bm = bmesh.new()
    bm.from_mesh(obj.data)
    visited = set()
    components = []
    for seed in bm.verts:
        if seed in visited:
            continue
        visited.add(seed)
        component = [seed]
        for vertex in component:
            for edge in vertex.link_edges:
                neighbor = edge.other_vert(vertex)
                if neighbor not in visited:
                    visited.add(neighbor)
                    component.append(neighbor)
        components.append(component)
    components.sort(key=len, reverse=True)
    residue = [v for part in components[1:] for v in part]
    if residue:
        bmesh.ops.delete(bm, geom=residue, context='VERTS')
    bmesh.ops.recalc_face_normals(bm, faces=list(bm.faces))
    bad_edges = sum(not edge.is_manifold for edge in bm.edges)
    bm.to_mesh(obj.data)
    bm.free()
    if bad_edges:
        raise ValueError(f"{obj.name}: {bad_edges} non-manifold junction edges")
    return len(components), len(residue)


def collar_source(nodes, skeleton, materials, collection, *, voxel=.036, transfer=True):
    data = BoundMesh()
    fused_nodes = [node for node in nodes.values() if node.kind in {"stem", "limb", "ground", "pillar"}
                   or node.axis.order == 2 and node.axis.radii[0] > .072]
    for node in fused_nodes:
        sides = 104 if node.kind == "stem" else 44 if node.kind in ("limb", "pillar", "ground") else 24
        weighted_tube(data, node, skeleton, sides, 1)
    src = data.object("Axial bark projection", [materials["bark"]], collection)
    fused = copy_mesh(src, "Banyan_FusedWood_Sculpt", collection, 1.)
    mod = fused.modifiers.new("Fuse pillar shoulders, forks and surface roots", "REMESH")
    mod.mode = "VOXEL"
    mod.voxel_size = voxel
    mod.use_smooth_shade = True
    apply(fused, mod)
    mod = fused.modifiers.new("Round fusion seam", "SMOOTH")
    mod.factor = .70
    mod.iterations = 4
    apply(fused, mod)
    count, removed = keep_connected_shell(fused)
    print(f"Banyan: continuous wood, {len(fused.data.vertices)} vertices, {count} shells before cleanup; removed {removed} isolated vertices", flush=True)
    bind = []
    if transfer:
        transferred_projection(src, fused, {})
        bind = project_bindings(src, fused, data.bindings)
    bpy.data.objects.remove(src, do_unlink=True)
    return fused, bind, {node.axis.name for node in fused_nodes}


def refine_sculpt(wood, height_image):
    subdiv = wood.modifiers.new("Subdivide for axial bark relief", "SUBSURF")
    subdiv.subdivision_type = "SIMPLE"
    subdiv.levels = 1
    subdiv.render_levels = 1
    texture = bpy.data.textures.new("Banyan axial bark height (m)", "IMAGE")
    texture.image = height_image
    displace = wood.modifiers.new("Meso bark relief", "DISPLACE")
    displace.texture = texture
    displace.texture_coords = "UV"
    displace.uv_layer = "SurfaceUV"
    displace.mid_level = .5
    displace.strength = .026


def build_wood(nodes, levels, skeleton, rig, lods, materials, study, height_image):
    wood, weights, fused = collar_source(nodes, skeleton, materials, study)
    skin(wood, weights, rig)
    for index, ratio in enumerate((.28, .074, .034)):
        lod = copy_mesh(wood, f"Banyan_FusedWood_LOD{index}", lods[index], 1.)
        decimate = lod.modifiers.new("Preserve low-curvature bark and contact silhouette", "DECIMATE")
        decimate.ratio = ratio
        decimate.use_collapse_triangulate = True
        bpy.context.view_layer.objects.active = lod
        bpy.ops.object.modifier_move_up(modifier=decimate.name)
        apply(lod, decimate)
    refine_sculpt(wood, height_image)
    for index, collection in enumerate(lods):
        small, shoots, roots = BoundMesh(), BoundMesh(), BoundMesh()
        for node in nodes.values():
            order, name = node.axis.order, node.axis.name
            if node.kind == "aerial":
                if index == 0 or node.axis.lengths[-1] >= (1.48 if index == 1 else 2.18):
                    weighted_tube(roots, node, skeleton, (8, 6, 4)[index], (1, 2, 3)[index])
                continue
            if node.kind not in ("limb", "crown", "shoot", "stem"):
                continue
            if order > (5, 4, 3)[index]:
                continue
            axis = node.axis
            if name in fused:
                if axis.radii[-1] >= .050:
                    continue
                FUSE_END = .091
                tail = next((i for i, r in enumerate(axis.radii) if r < FUSE_END), len(axis.radii) - 2)
                tail = max(0, min(tail, len(axis.radii) - 2) - 2)
                axis = replace(axis, points=axis.points[tail:], radii=axis.radii[tail:], lengths=axis.lengths[tail:])
            if order >= 4:
                reachable = node.axis.points[-1].z < 6.5
                sides = (9 if reachable else 4) if order == 5 else (6 if index == 0 else 4)
                step = 1 if reachable and index == 0 else 3
                weighted_tube(shoots, node, skeleton, sides, step, axis=axis)
            else:
                weighted_tube(small, node, skeleton, (12, 9, 7)[index], (2, 3, 4)[index], axis=axis)
        for data, name, material in ((small, "Branch", materials["bark"]), (shoots, "Shoot", materials["twig"]), (roots, "Aerial", materials["young"])):
            if not data.faces:
                continue
            obj = data.object(f"Banyan_{name}_LOD{index}", [material], collection)
            skin(obj, data.bindings, rig)


def collision_meshes(nodes, collection, material):
    for name, node in nodes.items():
        is_pillar = node.kind == "pillar" and not name.endswith("Coalescing")
        is_main_foot = name.startswith("Foot_") and node.axis.radii[0] > .29
        if node.kind != "stem" and not is_pillar and not is_main_foot:
            continue
        axis = node.axis
        if node.kind == "stem":
            end = next(i for i, p in enumerate(axis.points) if p.z > 4.1)
            axis = replace(axis, points=axis.points[:end + 1], radii=axis.radii[:end + 1], lengths=axis.lengths[:end + 1])
        axis = replace(axis, radii=[r * (.88 if is_main_foot else .92) for r in axis.radii])
        data = MeshData()
        tube(data, axis, 10 if node.kind == "stem" else 7, step=5 if is_pillar else 4)
        data.object("COL_" + name, [material], collection)
