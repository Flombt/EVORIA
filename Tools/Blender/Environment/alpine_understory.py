"""Station-driven plants, debris and ground structure for the alpine integration plot."""

from collections import Counter
from dataclasses import dataclass
from math import cos, exp, hypot, pi, radians, sin, tan, tau
import random

import bmesh
import bpy
import numpy as np
from mathutils import Quaternion, Vector

from build_alpine_forest import (
    GROUND, PLOT, REPO, SEED, SUN_ELEVATION, SUN_HEADING, TREES, append, bell, collection, env_noise,
    exposure, mesh_object, msg, scene_instance, source_file, station,
)
from nature_tree_grounding import coordinates, set_point_field
import soil_v2


def mesh_template(path, obj_name, owner, *, name=None):
    obj, = append(path, "objects", [obj_name])
    obj.name = name or obj.name
    obj["evoria_source_file"] = path.relative_to(REPO).as_posix()
    obj.hide_viewport = obj.hide_render = False
    obj.location = (0,0,0)
    owner.objects.link(obj)
    return obj


def bank_collection(path, asset_name, library):
    template, = append(path, "collections", [asset_name])
    template.name = f"Model · {asset_name}"
    template.hide_render = template.hide_viewport = False
    template["evoria_source_file"] = path.relative_to(REPO).as_posix()
    library.children.link(template)
    return template


def split_grass(library):
    bank = collection("Templates · Grass morphologies", library)
    path = source_file("Grass/*GRASS_LIBRARY*.blend")
    obj, = append(path,"objects",["Grass Organs · 15 profiles × orientations and wind phases"])
    source = bmesh.new()
    source.from_mesh(obj.data)
    index = source.verts.layers.int["GrassBank"]
    for organ in range(15):
        # The source contains eight headings and three wind phases per morphotype.
        # Keep phase zero. Yaw is applied to our actual terrain-facing candidate.
        shape = source.copy()
        layer = shape.verts.layers.int[index.name]
        outside = [v for v in shape.verts if v[layer] != (organ*8)*3]
        bmesh.ops.delete(shape, geom=outside, context="VERTS")
        mesh = bpy.data.meshes.new(f"EVORIA grass blade {organ:02d}")
        for material in obj.data.materials:
            mesh.materials.append(material)
        shape.to_mesh(mesh)
        blade = bpy.data.objects.new(mesh.name, mesh)
        blade["evoria_source_file"] = path.relative_to(REPO).as_posix()
        bank.objects.link(blade)
        shape.free()
    source.free()
    bpy.data.objects.remove(obj)
    return bank


def connected_shapes(mesh):
    adjacent = [[] for _ in mesh.vertices]
    for e in mesh.edges:
        a,b = e.vertices
        adjacent[a].append(b)
        adjacent[b].append(a)
    refs = np.full(len(adjacent),-1,dtype=np.int32)
    groups = []
    for start in range(len(adjacent)):
        if refs[start] >= 0:
            continue
        serial = len(groups)
        group, pending = [], [start]
        refs[start] = serial
        while pending:
            i = pending.pop()
            group.append(i)
            for neighbour in adjacent[i]:
                if refs[neighbour] < 0:
                    refs[neighbour] = serial
                    pending.append(neighbour)
        groups.append(group)
    faces = [[] for _ in groups]
    for face in mesh.polygons:
        vertices = tuple(face.vertices)
        faces[refs[vertices[0]]].append((vertices, face.material_index, face.use_smooth))
    return groups, faces


def litter_bank(path, source_name, name, library, count, preferred):
    obj, = append(path,"objects",[source_name])
    bank = collection("Templates · "+name,library)
    verts = coordinates(obj.data)
    groups, faces = connected_shapes(obj.data)
    candidates = []
    for index, group in enumerate(groups):
        shape = verts[group]
        diameter = max(np.ptp(shape[:,0]),np.ptp(shape[:,1]))
        if len(faces[index]) > 2 and preferred[0] <= diameter <= preferred[1]:
            candidates.append(index)
    rng = random.Random(f"{SEED}/{path.stem}")
    for serial,index in enumerate(rng.sample(candidates,min(count,len(candidates)))):
        indices = groups[index]
        shape = verts[indices].copy()
        shape[:,:2] -= np.mean(shape[:,:2],axis=0)
        shape[:,2] -= np.percentile(shape[:,2], 12)
        remap = {i:j for j,i in enumerate(indices)}
        polys = faces[index]
        item = mesh_object(f"{name} · {serial:02d}",shape,[
            tuple(remap[v] for v in f) for f,_,_ in polys],bank)
        for material in obj.data.materials:
            item.data.materials.append(material)
        for poly,(_,slot,smooth) in zip(item.data.polygons,polys):
            poly.material_index,poly.use_smooth = slot,smooth
        item["evoria_source_file"] = path.relative_to(REPO).as_posix()
    bpy.data.objects.remove(obj)
    if not bank.objects:
        raise ValueError(f"{path.name}: no reusable geometric fragments")
    return bank


def named_asset(path, library):
    with bpy.data.libraries.load(str(path)) as (source, _):
        options = [name for name in source.collections if name.endswith(" · Main asset")]
    if len(options) != 1:
        raise ValueError(f"{path.name}: expected a single asset collection")
    return bank_collection(path, options[0], library)


@dataclass
class Entry:
    position: tuple[float,float,float]
    scale: tuple[float,float,float]
    angles: tuple[float,float,float]
    prototype: int
    ground_z: float


def instance_batch(name, entries, bank, owner):
    if not entries:
        return None
    if not len(bank.objects):
        raise ValueError(f"{bank.name}: bag of prototypes is empty")
    out = mesh_object(name, [entry.position for entry in entries], [], owner)
    n = len(entries)
    scales = out.data.attributes.new("evoria_instance_scale","FLOAT_VECTOR","POINT")
    angles = out.data.attributes.new("evoria_instance_euler_rad","FLOAT_VECTOR","POINT")
    scales.data.foreach_set("vector", np.array([s.scale for s in entries],dtype=np.float32).ravel())
    angles.data.foreach_set("vector", np.array([s.angles for s in entries],dtype=np.float32).ravel())
    for key, values, kind in (
        ("evoria_prototype",np.array([s.prototype for s in entries],dtype=np.int32),"INT"),
        ("evaluated_ground_z_m",np.array([s.ground_z for s in entries],dtype=np.float32),"FLOAT"),
        ("anchor_burial_m",np.array([s.ground_z-s.position[2] for s in entries],dtype=np.float32),"FLOAT"),
    ):
        set_point_field(out.data,key,values,kind)

    node_group = bpy.data.node_groups.new(name+" · linked instances","GeometryNodeTree")
    node_group.is_modifier = True
    for direction in ("INPUT","OUTPUT"):
        node_group.interface.new_socket(name="Geometry",in_out=direction,socket_type="NodeSocketGeometry")
    nodes,links = node_group.nodes,node_group.links
    src = nodes.new("NodeGroupInput")
    out_node = nodes.new("NodeGroupOutput")
    info = nodes.new("GeometryNodeCollectionInfo")
    info.inputs["Collection"].default_value = bank
    info.inputs["Separate Children"].default_value = True
    info.inputs["Reset Children"].default_value = True
    inst = nodes.new("GeometryNodeInstanceOnPoints")
    inst.inputs["Pick Instance"].default_value = True
    convert = nodes.new("FunctionNodeEulerToRotation")
    for title,attr,kind,vert in (("Prototype","evoria_prototype","INT",80),
                                 ("Rotation","evoria_instance_euler_rad","FLOAT_VECTOR",-70),
                                 ("Scale","evoria_instance_scale","FLOAT_VECTOR",-215)):
        node = nodes.new("GeometryNodeInputNamedAttribute")
        node.data_type = kind
        node.inputs["Name"].default_value = attr
        node.location = (0,vert)
        if title=="Rotation":
            links.new(node.outputs["Attribute"],convert.inputs["Euler"])
            links.new(convert.outputs["Rotation"],inst.inputs["Rotation"])
        else:
            links.new(node.outputs["Attribute"],inst.inputs["Instance Index" if title=="Prototype" else title])
    src.location,info.location,convert.location,inst.location,out_node.location = (
        (-20,360),(0,225),(190,-70),(390,300),(620,300))
    links.new(src.outputs["Geometry"],inst.inputs["Points"])
    links.new(info.outputs["Instances"],inst.inputs["Instance"])
    links.new(inst.outputs["Instances"],out_node.inputs["Geometry"])
    mod = out.modifiers.new("EVORIA · Points to instances","NODES")
    mod.node_group = node_group
    out["evoria_placement_seed"] = SEED
    out["evoria_placement_count"] = n
    return out


def asset_probes(obj, coarse=.006):
    """Use actual outer tip samples rather than a blanket radial clearance."""
    v=coordinates(obj.data)
    if not len(v):
        return ((0,0,0),)
    samples = [(0.,0.,0.)]
    for bearing in range(8):
        θ = bearing*tau/8
        pos = v[:,0]*cos(θ)+v[:,1]*sin(θ)
        i = int(np.argmax(pos))
        if pos[i] > coarse:
            samples.append(tuple(float(f) for f in v[i]))
    return tuple(samples)


def planted_in_wood(trunks,x,y,yaw,scale,witnesses):
    extent = max(hypot(a,b) for a,b,_ in witnesses)*scale
    for trunk in trunks:
        reach = float(trunk.radii.max())+extent
        if abs(trunk.x-x) > reach or abs(trunk.y-y) > reach:
            continue
        if trunk.collision(x,y,yaw,scale,witnesses):
            return True
    return False


@dataclass(frozen=True)
class Rock:
    x: float
    y: float
    yaw: float
    semiaxes: tuple[float,float]

    def covers(self,x,y,padding=0.):
        dx,dy = x-self.x,y-self.y
        c,s = cos(self.yaw),sin(self.yaw)
        a,b = self.semiaxes
        return ((dx*c+dy*s)/(a+padding))**2+((-dx*s+dy*c)/(b+padding))**2 < 1.


def add_rocks(support,trunks,groups,library):
    rock_library = [named_asset(source_file(f"Rocks/Geologie/GEO-{code}-*.blend"),library)
                    for code in ("042","037","147","148")]
    # Two formations, discontinuous along the shallow shoulder and near the damp hollow.
    positions = [
        (-1.42,-3.04,1.39,21,2),(-1.85,-2.62,.92,-16,3),(-1.10,-3.34,.73,54,1),
        (2.31,-.27,1.44,112,0),(2.65,.21,1.04,105,1),(2.89,.51,.73,152,2),
        (2.54,.87,.61,52,1),(3.10,1.16,.83,19,3),(-3.04,1.56,1.12,-4,2),
        (-3.46,2.01,.87,-30,1),(-1.34,4.19,.84,145,3),(1.72,3.54,.82,13,0),
        (4.72,-.06,.77,94,0),(-4.65,-4.18,.97,41,3),
    ]
    footprint = []
    for i,(x,y,scale,az,index) in enumerate(positions):
        template = rock_library[index]
        yaw = az*pi/180
        body = next(obj for obj in template.all_objects if obj.type=="MESH" and
                    ("Rock body" in obj.name or "rock body" in obj.name.lower()))
        verts = coordinates(body.data)
        probes = asset_probes(body)
        if planted_in_wood(trunks,x,y,yaw,scale,probes):
            continue
        dims = np.ptp(verts,axis=0)*scale
        normal = support.normal(x,y,.19)
        up = Vector((0,0,1.))
        tilt = up.rotation_difference(up.lerp(normal,.60))
        burial = .26*float(dims[2])
        z = support.z(x,y)-float(verts[:,2].min())*scale-burial
        stone = scene_instance(f"Rock {i+1:02d} · {template.name[8:]}",template,groups["Rocks"],
                               (x,y,z),yaw,scale,tilt)
        stone["evoria_burial_m"] = burial
        footprint.append(Rock(x,y,yaw,(float(dims[0])*.43,float(dims[1])*.43)))
    msg("ROCKS",len(footprint))
    return footprint


def candidates(bounds, attempts, rule, *, core_attempts=None):
    lo,hi = bounds
    for ix in range(lo,hi):
        for iy in range(lo,hi):
            rng = random.Random(f"{SEED}/{rule}/{ix}/{iy}")
            is_inner = -PLOT <= ix < PLOT and -PLOT <= iy < PLOT
            count = core_attempts if is_inner and core_attempts is not None else attempts
            for _ in range(count):
                yield ix+rng.random(),iy+rng.random(),rng


def scatter_fields(x,y):
    damp,mineral,track = station(x,y)
    light = exposure(x,y)
    plant_water = .43 + .60*damp
    mosaic = .48 + .45*env_noise(x,y,1.12,2.8) + .34*env_noise(x,y,.46,7.6)
    return damp,mineral,track,light,plant_water,max(.08,min(1.,mosaic))


def apply_deadwood_surface(branch):
    """Scene-local damp wood on the reused NAT branch geometry."""
    for slot in branch.material_slots:
        source=slot.material
        material=source.copy()
        material.name=f"{source.name} · aged forest-floor variant"
        material.use_nodes=True
        nodes=material.node_tree.nodes
        links=material.node_tree.links
        bsdf=next(node for node in nodes if node.type=="BSDF_PRINCIPLED")
        uv=nodes.new("ShaderNodeTexCoord")
        stretch=nodes.new("ShaderNodeVectorMath")
        stretch.operation="MULTIPLY"
        stretch.inputs[1].default_value=(2.8,35.,37.)
        grain=nodes.new("ShaderNodeTexNoise")
        grain.inputs["Scale"].default_value=1.6
        grain.inputs["Detail"].default_value=5.0
        ramp=nodes.new("ShaderNodeValToRGB")
        ramp.color_ramp.elements[0].position=.16
        ramp.color_ramp.elements[1].position=.87
        ramp.color_ramp.elements[0].color=(.037,.023,.013,1.)
        ramp.color_ramp.elements[1].color=(.175,.105,.052,1.)
        bump=nodes.new("ShaderNodeBump")
        bump.inputs["Strength"].default_value=.43
        bump.inputs["Distance"].default_value=.017
        bsdf.inputs["Roughness"].default_value=.87
        links.new(uv.outputs["Object"],stretch.inputs[0])
        links.new(stretch.outputs[0],grain.inputs["Vector"])
        links.new(grain.outputs["Fac"],ramp.inputs["Fac"])
        links.new(ramp.outputs["Color"],bsdf.inputs["Base Color"])
        links.new(grain.outputs["Fac"],bump.inputs["Height"])
        links.new(bump.outputs["Normal"],bsdf.inputs["Normal"])
        for node,where in ((uv,(-980,-300)),(stretch,(-770,-300)),(grain,(-580,-300)),
                           (ramp,(-340,-240)),(bump,(-320,-530))):
            node.location=where
        material.diffuse_color=(.086,.053,.025,1.)
        slot.material=material


def fit_background_palette(palette):
    """Submerge broad root fans in the local peripheral LOD prototype."""
    members = [o for o in palette.all_objects if o.type=="MESH"]
    for obj in members:
        if not any(term in obj.name.lower() for term in ("bole","trunk","collet","wood","fût","fir_core","birch_axes","fir_boughs")):
            continue
        if obj.data.users > 1:
            obj.data = obj.data.copy()
        pos=coordinates(obj.data)
        radius=np.hypot(pos[:,0],pos[:,1])
        foot=(pos[:,2] < .72) & (radius > .42)
        blend=np.clip((radius[foot]-.42)/.26,0.,1.)
        blend=blend*blend*(3.-2.*blend)
        ceiling=-.32
        pos[foot,2] -= blend*np.maximum(0.,pos[foot,2]-ceiling)
        obj.data.vertices.foreach_set("co",pos.ravel())
        obj.data.update()
        for slot in obj.material_slots:
            mat=slot.material
            if mat is None or not mat.use_nodes:
                continue
            node=next((n for n in mat.node_tree.nodes if n.type=="BSDF_PRINCIPLED"),None)
            if node is None or not node.inputs["Base Color"].is_linked:
                continue
            mat=mat.copy()
            mat.name += " · woodland surrounds"
            node=next(n for n in mat.node_tree.nodes if n.type=="BSDF_PRINCIPLED")
            links=mat.node_tree.links
            socket=node.inputs["Base Color"]
            original=socket.links[0].from_socket
            tint=mat.node_tree.nodes.new("ShaderNodeMixRGB")
            tint.blend_type="MULTIPLY"
            tint.inputs[0].default_value=.68
            tint.inputs[2].default_value=(.51,.38,.245,1.)
            tint.location=(node.location.x-240,node.location.y+175)
            links.new(original,tint.inputs[1])
            links.new(tint.outputs[0],socket)
            slot.material=mat


def woodland_surrounds(support, groups, library):
    path = REPO / "ENVIRONMENT_PROTOTYPES/EVORIA_ECOSYSTEM_PROTOTYPE_V1.blend"
    exemplars = ("T17 · Far shoulder maple · Maple L2", "T16 · Fir on east slope · Fir L2",
                 "T14 · Birch along south edge · Birch L2")
    imported = append(path,"objects",list(exemplars))
    palettes = [obj.instance_collection for obj in imported]
    for palette in palettes:
        fit_background_palette(palette)
    for palette in palettes:
        library.children.link(palette)
    for obj in imported:
        bpy.data.objects.remove(obj)
    rng = random.Random(f"{SEED}/periphery")
    for row,(y_lo,y_hi,distance) in enumerate(((7.4,11.3,2.95),(12.3,16.2,2.50),(17.2,25.9,2.55),(25.2,39,3.55))):
        x = -24.
        while x < 24.:
            x += rng.uniform(distance,distance*1.57)
            y = rng.uniform(y_lo,y_hi)
            typ = rng.choices((0,1,2),weights=(10,58,32))[0]
            scale = rng.uniform(.72,1.34) if row else rng.uniform(.59,1.12)
            scene_instance(f"Woodland continuation · {row+1}",palettes[typ],groups["Periphery"],
                           (x,y,support.z(x,y)-.045),rng.uniform(0,tau), scale)
    for x,y,typ in ((-8,-2,1),(-10,1.5,1),(-7,1.3,2),(-11,-1,0),(8.2,-1.7,1),
                    (7.5,2.2,1),(10.1,3.9,2),(12.3,2.5,0), (12.,-7,1),(-10,-8,2),(-13.1,8.40,1),(-16.9,13.07,1),(-11.5,13.8,0),
                    (-19.4,19.5,1),(11.9,9.24,2),(15.8,10.64,1),(8.5,10.4,1)):
        scene_instance("Woodland continuation · side",palettes[typ],groups["Periphery"],
                       (x,y,support.z(x,y)-.04),rng.uniform(0,tau),rng.uniform(.7,1.04))



    # Break up the view back across the plot from the northern inspection point.
    # The low, irregular southeast stand leaves the solar opening intact.
    lower_rng = random.Random(f"{SEED}/southern woodland")
    # Reserve the actual rising solar rays through the southern approach.
    # Nearer trees become saplings in this patch of the peripheral woodland.
    sun_slope = tan(radians(SUN_ELEVATION))
    south_rate = -sin(radians(SUN_HEADING))
    projection = cos(radians(SUN_HEADING)) / south_rate
    tree_extents = []
    for template in palettes:
        bounds = [Vector(v) for obj in template.all_objects if obj.type=="MESH" for v in obj.bound_box]
        height = max(v.z for v in bounds)
        radius = max(hypot(v.x,v.y) for v in bounds)
        tree_extents.append((height,radius))
    for band,(y_near,y_far,pace) in enumerate(((7.,11.4,2.52),(13.1,19.5,2.55),(20.4,32.6,3.8))):
        x=-26.
        while x<24.:
            x+=lower_rng.uniform(pace,pace*1.6)
            y=-lower_rng.uniform(y_near,y_far)
            s=lower_rng.uniform(.58,1.04)
            variant=lower_rng.choices((0,1,2),weights=(22,51,27))[0]
            yaw=lower_rng.uniform(0,tau)
            z=support.z(x,y)-.075
            height,radius=tree_extents[variant]
            solar_window=abs(x + projection*y) < PLOT*(1.+projection) + radius*1.32
            if solar_window:
                clearance=(-PLOT-y)*sun_slope/south_rate - z - .84
                s=min(s, max(0.,clearance)/(height+radius*sun_slope/south_rate))
                if s<.28:
                    continue
            scene_instance(f"Southern woodland · {band+1}",palettes[variant],groups["Periphery"],
                           (x,y,z),yaw,s)


def scatter_grass(support,closure,stones,groups,library):
    bank = split_grass(library)
    prototypes = list(bank.objects)
    shapes = [asset_probes(o) for o in prototypes]
    entries = []
    for x,y,rng in candidates((-10,10),580,"grass",core_attempts=2550):
        inner = abs(x)<PLOT and abs(y)<PLOT
        damp,mineral,track,light,water,patch = scatter_fields(x,y)
        dapple = abs(env_noise(x,y,.91,4.6))
        density = ((.18+.79*patch)*water*(1-.86*track)*(1-.37*mineral) *
                   (.63+.36*light+.21*dapple))
        # Fade to a sparse recolonization further into the technical surrounds.
        if not inner:
            density *= .70 * exp(-((max(abs(x),abs(y))-PLOT)/3.4)**2)
        if rng.random() > density:
            continue
        if any(rock.covers(x,y) for rock in stones):
            continue
        # The master codes morphotypes 0–10 as varied leaves and 11–14 as taller stems.
        index = rng.randrange(15 if rng.random() < .16*light + .035 else 11)
        yaw = rng.random()*tau
        scale = rng.uniform(.58,1.22)*(.84 + .22*patch + .24*damp)*(1.-.26*track)
        if planted_in_wood(closure,x,y,yaw,scale,shapes[index]):
            continue
        z = support.z(x,y)
        entries.append(Entry((x,y,z-.004),(scale,scale,scale),(.035*rng.uniform(-1,1),0,yaw),index,z))
    obj = instance_batch("Graminoid mosaic · brachypodium and deschampsia organs",entries,bank,groups["Grass"])
    return obj,entries


def fern_templates(library):
    source = source_file("Plants/*FERN*.blend")
    variants = []
    for name in ("01 · Couronne adulte","02 · Jeune couronne","03 · Déroulement des crosses"):
        template = collection("Model · Dryopteris · "+name,library)
        fern = mesh_template(source,name,template)
        variants.append((template,asset_probes(fern)))
    return variants


def assemble_understory(support,closure,stones,groups,library):
    rng = random.Random(f"{SEED}/ferns")
    templates = fern_templates(library)
    scenes = [
        (-1.93,-3.55,0,.92),(-1.93,-2.51,1,.91),(1.78,-3.09,0,1.0),(2.70,-2.54,1,1.05),
        (3.93,-1.46,2,.75),(-3.46,-.89,0,.93),(-3.18,.62,0,1.14),(-2.51,1.45,0,1.07),
        (-2.72,1.89,1,.86),(-1.93,2.24,2,1.0),(-3.38,3.36,0,1.13),(-4.62,3.42,1,.95),
        (-.96,2.89,1,.99),(-.98,3.96,1,.92),(1.91,2.44,0,.9),(2.94,3.71,1,.9),
        (-4.65,.83,1,.94),(-4.31,-.26,2,1.),
        (-6.22,1.6,0,1.12),(-6.19,-1.4,0,1.18),(6.28,1.40,0,1.1),(7.2,5.3,0,1.2),
        (-.03,6.42,0,1.15),(4.5,6.7,0,1.20),(-3.47,6.31,0,1.06),
        (-1.24,-3.88,1,1.17),(1.72,-4.11,0,1.20),(2.32,-3.62,1,1.20),
        (2.65,-4.45,0,1.16),(-2.48,-4.08,0,1.07),(-2.27,-3.47,1,1.03),
        (-2.77,-2.13,1,1.03),(-.44,1.32,1,1.07),(1.83,.78,1,1.08),
        (3.60,2.80,0,1.17),(3.62,-1.61,1,1.05),(4.45,3.43,1,1.10),
        (-3.79,4.98,1,1.07),(-1.65,4.25,0,.98),(.57,5.23,1,.98),
    ]
    counts=Counter()
    for x,y,index,scale in scenes:
        template,probes=templates[index]
        yaw=rng.uniform(0,tau)
        if any(rock.covers(x,y) for rock in stones) or planted_in_wood(closure,x,y,yaw,scale,probes):
            continue
        z=support.z(x,y)
        f=scene_instance("Dryopteris filix-mas",template,groups["Understory"],(x,y,z-.013),yaw,scale)
        f["evoria_ground_support_z_m"]=z
        f["evoria_ground_anchor_kind"]="stipe emergence"
        counts["Dryopteris"]+=1

    vaccinium = bank_collection(source_file("Plants/*VACCINIUM*.blend"),"FLORA_LOD1 · floraison",library)
    for x,y,s in ((-3.57,-1.94,.97),(-4.11,-.34,.88),(-3.77,.08,.92),(-2.59,2.37,1.1),
                  (-3.92,3.24,.91),(-.93,3.78,1.08),(.81,3.37,.9),(2.98,3.77,1.0),
                  (-2.00,4.86,.75),(3.95,.43,.99),(3.52,2.24,.93),(-2.58,-4.04,.98),
                  (2.41,-3.59,.77),(3.07,-3.37,.92),(-6.9,-2.0,1.),(4.4,6.3,1.1)):
        yaw=rng.uniform(0,tau)
        probes=((0,0,0),(.21,0,.17),(-.21,0,.17),(0,.21,.17),(0,-.21,.17))
        if not planted_in_wood(closure,x,y,yaw,s,probes) and not any(r.covers(x,y) for r in stones):
            scene_instance("Vaccinium myrtillus",vaccinium,groups["Understory"],
                           (x,y,support.z(x,y)-.009),yaw,s)
            counts["Vaccinium"]+=1
    for serial in range(133):
        x,y = rng.uniform(-12,12),rng.uniform(5.15,20.)
        if env_noise(x,y,.4,3.3)<-.43 or rng.random()>.64:
            continue
        template,_=templates[serial%2]
        scene_instance("Dryopteris · further woodland",template,groups["Periphery"],
                       (x,y,support.z(x,y)-.015),rng.uniform(0,tau),rng.uniform(.82,1.30))

    south = random.Random(f"{SEED}/southern understory")
    for serial in range(104):
        x,y=south.uniform(-16,9),south.uniform(-17.,-5.3)
        if env_noise(x,y,.42,1.40)<-.20 or south.random()<.24:
            continue
        template,_=templates[serial%2]
        scene_instance("Dryopteris · southern edge",template,groups["Periphery"],
                       (x,y,support.z(x,y)-.013),south.uniform(0,tau),south.uniform(.84,1.28))
    return counts


def flower_layer(support,closure,stones,groups,library):
    choices = (
        ("Oxalis acetosella",((-2.34,-.03,.82),(-3.2,-.63,.67),(-2.72,2.39,.76),(3.97,3.47,.72))),
        ("Fragaria vesca",((-1.36,-2.98,.65),(1.77,-2.73,.64),(2.6,.81,.76),(-3.10,3.29,.56))),
        ("Ajuga reptans",((-2.85,.30,.71),(1.25,2.66,.61),(-1.36,3.56,.64))),
        ("Primula elatior",((-1.16,-3.85,.55),(1.6,-2.1,.69),(-1.96,1.94,.59))),
        ("Silene dioica",((1.9,-1.51,.60),(2.7,.53,.80),(-2.43,3.83,.57))),
        ("Viola reichenbachiana",((-2.5,-1.31,.84),(-1.48,-4.03,.49),(-2.1,1.27,.62))),
    )
    counts = Counter()
    for taxon,patches in choices:
        pattern=taxon.upper().replace(" ","_")
        template=bank_collection(source_file(f"Plants/Fleurs/FLORA_{pattern}_01.blend"),taxon+" · Open",library)
        leaves = [obj for obj in template.all_objects if obj.type=="MESH" and obj.name.startswith(("Leaf blades","Axes"))]
        probes = tuple(p for obj in leaves for p in asset_probes(obj)) or ((0,0,0),)
        for x,y,rng in candidates((-5,5),18,taxon):
            damp,mineral,track,light,_,mosaic = scatter_fields(x,y)
            patch=max(bell(x,y,px,py,w,w*.69) for px,py,w in patches)
            if taxon.startswith(("Fragaria","Silene","Primula")):
                habitat = .26+.70*light
            else:
                habitat = .47+.54*damp-.27*light
            if rng.random() > .78*patch*habitat*(1.-.83*track) or any(r.covers(x,y) for r in stones):
                continue
            scale=rng.uniform(.78,1.22)
            yaw=rng.uniform(0,tau)
            if planted_in_wood(closure,x,y,yaw,scale,probes):
                continue
            z=support.z(x,y)
            scene_instance(taxon,template,groups["Flowers"],(x,y,z-.004),yaw,scale)
            counts[taxon]+=1
    return counts


def organic_banks(library):
    specifications = {
        "Leaf":("GEO-103","Litter · leaf skeletons and fragments",17,(.027,.158)),
        "Fragment":("GEO-105","Litter · leaf skeletons and fragments",14,(.012,.086)),
        "Needle":("GEO-104","Litter · tapered conifer needles",13,(.012,.072)),
        "Bark and twig":("GEO-150","Debris · bark and woody fragments",18,(.027,.181)),
    }
    result={}
    for name,(code,obj,count,dimensions) in specifications.items():
        result[name]=litter_bank(source_file(f"Ground/Geologie/{code}-*.blend"),obj,name,library,count,dimensions)
    cone=collection("Templates · Small fallen cones",library)
    mesh_template(source_file("Natural_Details/pomme_de_pin.blend"),"pomme_de_pin",cone)
    result["Pine cone"]=cone
    return result


def tangent_angles(normal, yaw, upright=0.):
    up=Vector((0.,0.,1.))
    q=up.rotation_difference(up.lerp(normal,1.-upright)) @ Quaternion(up,yaw)
    return tuple(q.to_euler())


def organic_layer(support,closure,stones,groups,library):
    banks=organic_banks(library)
    bags={name:[] for name in banks}
    witnesses={name:[asset_probes(o) for o in bank.objects] for name,bank in banks.items()}
    for name,bank in banks.items():
        attempts={"Leaf":170,"Fragment":145,"Needle":410,"Bark and twig":46,"Pine cone":3}[name]
        for x,y,rng in candidates((-6,6),attempts,name):
            damp,mineral,track,light,_,mosaic=scatter_fields(x,y)
            maple=bell(x,y,TREES[0].x+.62,TREES[0].y+.93,3.65,5.12)
            conifers=max(bell(x,y,t.x,t.y,2.3,2.5) for t in TREES[1:])
            cluster=.46+.64*env_noise(x,y,2.20,7.5)+.28*env_noise(x,y,.68,2.0)
            local={"Leaf":.044+.76*maple,"Fragment":.43+.44*damp,
                   "Needle":.12+.85*conifers,"Bark and twig":.14+.52*conifers,
                   "Pine cone":.20*conifers}[name]
            if rng.random() > max(.012,cluster)*local*(1.-.38*track):
                continue
            if any(r.covers(x,y,.008) for r in stones):
                continue
            index=rng.randrange(len(bank.objects))
            yaw=rng.uniform(0,tau)
            scale=rng.uniform(.71,1.28) if name!="Pine cone" else rng.uniform(.45,.86)
            if planted_in_wood(closure,x,y,yaw,scale,witnesses[name][index]):
                continue
            normal=support.normal(x,y,.04)
            z=support.z(x,y)
            base=z- (.002 if name=="Needle" else .0035)
            if name=="Pine cone":
                # Fallen cones have a short contact chord across the scales.
                angles=(.92,rng.uniform(-.24,.22),yaw)
                base=z+.009
            else:
                angles=tangent_angles(normal,yaw)
            bags[name].append(Entry((x,y,base),(scale,scale,scale),angles,index,z))
    # Fine, directional drifts run into the bark of each tree. Category and
    # wind sector differ among trees. Placement uses the same collision test.
    drifts=(("Leaf",-.86,.60),("Needle",.88,.84),("Bark and twig",-1.92,.59),
            ("Needle",2.5,.70),("Fragment",-2.61,.64))
    for k,(trunk,(name,bearing,spread)) in enumerate(zip(closure,drifts)):
        rng=random.Random(f"{SEED}/drift/{k}")
        for _ in range(102):
            angle=rng.gauss(bearing,spread)
            x,y=trunk.contact_xy(angle,rng.uniform(.007,.206))
            index=rng.randrange(len(banks[name].objects))
            yaw=rng.uniform(0,tau)
            scale=rng.uniform(.66,1.03)
            if planted_in_wood(closure,x,y,yaw,scale,witnesses[name][index]):
                continue
            z=support.z(x,y)
            bags[name].append(Entry((x,y,z-.0015),(scale,)*3,
                                    tangent_angles(support.normal(x,y,.045),yaw),index,z))
    for k,trunk in enumerate(closure):
        rng=random.Random(f"{SEED}/sheltered litter/{k}")
        name="Leaf" if k==0 else "Fragment"
        for _ in range(47):
            angle=rng.gauss((.73,-1.37,1.48,-2.36,.91)[k],.43)
            x,y=trunk.contact_xy(angle,rng.uniform(.027,.37))
            index=rng.randrange(len(banks[name].objects))
            scale=rng.uniform(.96,1.45)
            yaw=rng.uniform(0,tau)
            if planted_in_wood(closure,x,y,yaw,scale,witnesses[name][index]):
                continue
            z=support.z(x,y)
            bags[name].append(Entry((x,y,z-.001),(scale,)*3,
                                    tangent_angles(support.normal(x,y,.045),yaw),index,z))
    for name,entries in bags.items():
        instance_batch(name+" · station-dependent forest litter",entries,banks[name],groups["Litter"])
    branch_bank=collection("Model · Branch on forest floor",library)
    branch=mesh_template(source_file("Deadwood/branche_bois_mort.blend"),"branche_bois_mort",branch_bank)
    apply_deadwood_surface(branch)
    branches=0
    for x,y,yaw,scale in ((-1.35,-2.35,.95,.55),(2.4,-1.06,-.51,.62),(-3.02,1.67,-.79,.72),
                           (.87,3.76,-.22,.63),(-4.33,2.47,.84,.65),(-.39,4.66,.99,.56)):
        if not planted_in_wood(closure,x,y,yaw,scale,asset_probes(branch)) and not any(r.covers(x,y) for r in stones):
            up=Vector((0,0,1))
            tilt=up.rotation_difference(up.lerp(support.normal(x,y,.36),.94))
            scene_instance("Old broken branch",branch_bank,groups["Litter"],(x,y,support.z(x,y)-.022),
                           yaw,scale,tilt)
            branches+=1
    return bags,branches


def moss_layer(support,closure,stones,groups,library):
    path=source_file("Ground/EVORIA_12X12*07*.blend")
    bank=collection("Templates · Hypnum cupressiforme M07",library)
    for obj in append(path,"objects",[f"Hypnum shoot family {i:02d}" for i in range(1,8)]):
        obj.hide_render=obj.hide_viewport=False
        obj["evoria_source_file"]=path.relative_to(REPO).as_posix()
        bank.objects.link(obj)
    probes=[asset_probes(o) for o in bank.objects]
    entries=[]
    knots=((-2.38,-2.3,.80,.62),(-1.18,-.34,.87,.56),(-3.10,.96,.93,.62),
           (-2.18,2.26,1.32,.68),(2.7,.90,.70,.42),(3.64,-1.67,.54,.49),
           (-3.73,3.80,.60,.48),(-.75,2.64,.52,.52),(-3.98,-1.04,.85,.67))
    for x,y,rng in candidates((-5,5),730,"Hypnum"):
        damp,_,track,light,_,mosaic=scatter_fields(x,y)
        patch=max(weight*bell(x,y,px,py,w,w*.64) for px,py,w,weight in knots)
        odds=(.09*damp + patch*(.74+.39*damp))*(1-.78*track)*(.88-.38*light+.39*mosaic)
        if rng.random() > odds or any(r.covers(x,y,.002) for r in stones):
            continue
        yaw=rng.uniform(0,tau)
        scale=rng.uniform(.61,1.34)
        index=rng.randrange(len(bank.objects))
        if planted_in_wood(closure,x,y,yaw,scale,probes[index]):
            continue
        z=support.z(x,y)
        entries.append(Entry((x,y,z-.003),(scale,scale,scale*.79),
                             tangent_angles(support.normal(x,y,.035),yaw),index,z))
    for k,trunk in enumerate(closure):
        rng=random.Random(f"{SEED}/collar-hypnum/{k}")
        bearing=(.43,-1.0,2.96,2.27,-1.47)[k]
        for _ in range(96 if k in (0,1,4) else 48):
            angle=rng.gauss(bearing,.47)
            x,y=trunk.contact_xy(angle,rng.uniform(.006,.145))
            index=rng.randrange(len(bank.objects))
            scale=rng.uniform(.78,1.08)
            if planted_in_wood(closure,x,y,angle,scale,probes[index]):
                continue
            z=support.z(x,y)
            entries.append(Entry((x,y,z-.001),(scale,)*3,(0.,0.,angle),index,z))
    obj=instance_batch("Hypnum · irregular mats on humid humus and collars",entries,bank,groups["Moss"])
    return obj,entries


def mineral_and_aggregates(support,definition,closure,stones,groups,library):
    path=source_file("Grass/*V2_NATIVE*.blend")
    aggregates=bank_collection(path,"SOIL V2 · Prototypes des mottes fragmentées",library)
    grit=bank_collection(path,"SOIL V2 · Fragments siliceux fins",library)
    # The source aggregate material uses placement-state attributes from another
    # site. Bind the shared V2 forest humus shader on the local copy.
    soil = bpy.data.objects[GROUND].data.materials[0]
    for obj in aggregates.objects:
        obj.data.materials.clear()
        obj.data.materials.append(soil)
    humified = litter_bank(source_file("Ground/Geologie/GEO-106-*.blend"),
                           "Litter · leaf skeletons and fragments","Humified organics",library,12,(.010,.061))
    bags={"aggregate":[], "grit":[], "humified":[]}
    for site in soil_v2.component_sites((-5,-5,5,5),definition,SEED):
        x,y=site.xy_m
        damp,mineral,track=station(x,y)
        organic = site.kind in {"crumb","aggregate"}
        if site.kind == "root":
            # Use local decomposed fibres/leaf chips for the fine organic
            # fraction. Their outlines come from the humus resource.
            bank,kind = humified,"humified"
            probability = (.32+.53*damp)*(1-.40*track)
        elif organic:
            bank,kind = aggregates,"aggregate"
            probability=(.14+.55*damp)*(1-.39*track)
        else:
            bank,kind = grit,"grit"
            probability=.33+.66*mineral
        if site.mask_threshold > probability or any(r.covers(x,y) for r in stones):
            continue
        radius=.5*site.diameter_m
        probes=((0,0,0),(radius,0,.003),(-radius,0,.003))
        if planted_in_wood(closure,x,y,site.yaw_rad,1.,probes):
            continue
        index=site.key[-1]%len(bank.objects)
        scale=site.diameter_m if kind!="humified" else .28+.36*site.emergence
        z=support.z(x,y)
        offset=scale*(.16-site.emergence*.46) if kind!="humified" else -.0018
        bags[kind].append(
            Entry((x,y,z+offset),(scale,scale,scale),
                  (0,0,site.yaw_rad),index,z))
    for x,y,rng in candidates((-5,5),40,"loose clasts"):
        damp,mineral,track=station(x,y)
        if rng.random() > (.058+.43*mineral)*(1.-.52*track) or any(r.covers(x,y) for r in stones):
            continue
        yaw=rng.uniform(0,tau)
        scale=rng.uniform(.018,.064)*(1.+.49*mineral)
        if planted_in_wood(closure,x,y,yaw,scale,((0,0,0),(.47,0,.06),(-.48,0,.06))):
            continue
        z=support.z(x,y)
        bags["grit"].append(Entry((x,y,z-.018*scale),(scale,scale,scale), (0,0,yaw),
                                   rng.randrange(len(grit.objects)),z))
    instance_batch("Coherent soil aggregates · SOIL-002",bags["aggregate"],aggregates,groups["Micro"])
    instance_batch("Embedded siliceous grains and loose gravel",bags["grit"],grit,groups["Micro"])
    instance_batch("Humified matter embedded between crumbs",bags["humified"],humified,groups["Micro"])
    return {key:len(bag) for key,bag in bags.items()}


def assemble(support,definition,closure,groups,library):
    rocks=add_rocks(support,closure,groups,library)
    under=assemble_understory(support,closure,rocks,groups,library)
    flowers=flower_layer(support,closure,rocks,groups,library)
    msg("UNDERSTORY",dict(under),dict(flowers))
    grass_obj,grass=scatter_grass(support,closure,rocks,groups,library)
    msg("GRASS",len(grass))
    moss_obj,moss=moss_layer(support,closure,rocks,groups,library)
    litter,branches=organic_layer(support,closure,rocks,groups,library)
    msg("ORGANIC",len(moss),{name:len(entries) for name,entries in litter.items()})
    mineral=mineral_and_aggregates(support,definition,closure,rocks,groups,library)
    woodland_surrounds(support,groups,library)
    checks=[]
    organic_objects = [obj.name for obj in groups["Litter"].objects if "evoria_placement_count" in obj]
    for tree,trunk in zip(TREES,closure):
        checks.append({"id":f"{tree.taxon}-collar-cover","type":"collar_cover",
                       "object":tree.taxon.replace("_"," "),
                       "carriers":{"vegetation":[grass_obj.name,moss_obj.name],"organic":organic_objects},
                       "margin_m":.22,"max_empty_sectors":4})
    return {"checks":checks,"plants":dict(under),"flowers":dict(flowers),"rocks":len(rocks),
            "grass":len(grass),"moss":len(moss),"organic":{name:len(entries) for name,entries in litter.items()},
            "dead_branches":branches,"substrate":mineral}
