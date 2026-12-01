"""
Convierte el modelo geométrico v2.2 (geometria.json) a formato nativo SketchUp (.skp)
usando la C API oficial de SketchUp (SketchUpAPI.dll), y a COLLADA (.dae).
"""
import ctypes
from ctypes import c_int, c_size_t, c_double, c_ubyte, c_bool, c_char_p, c_void_p, Structure, POINTER, byref
import json
import os
from pathlib import Path
import trimesh

BASE = Path(__file__).resolve().parent
DLL_DIR = Path(r"C:\Users\arias\.gemini\antigravity-cli\brain\4fe80556-2111-4825-8b8b-92e8c20fbe76\scratch\skp\sketchup_importer")

os.add_dll_directory(str(DLL_DIR))
su = ctypes.CDLL(str(DLL_DIR / "SketchUpAPI.dll"))

# SketchUp internal unit is inches (1 m = 39.37007874015748 inches)
M_TO_INCH = 1.0 / 0.0254


class SURef(Structure):
    _fields_ = [("ptr", c_void_p)]


class SUPoint2D(Structure):
    _fields_ = [("x", c_double), ("y", c_double)]


class SUPoint3D(Structure):
    _fields_ = [("x", c_double), ("y", c_double), ("z", c_double)]


class SUColor(Structure):
    _fields_ = [("red", c_ubyte), ("green", c_ubyte), ("blue", c_ubyte), ("alpha", c_ubyte)]


class SUMaterialInput(Structure):
    _fields_ = [
        ("num_uv_coords", c_size_t),
        ("uv_coords", SUPoint2D * 4),
        ("vertex_indices", c_size_t * 4),
        ("material", SURef),
    ]


class SUModelStatistics(Structure):
    _fields_ = [("entity_counts", c_int * 8)]


def check(res, msg=""):
    if res != 0:
        raise RuntimeError(f"SketchUp C API error {res} {msg}")


# Setup function prototypes
su.SUInitialize.argtypes = []
su.SUInitialize.restype = None

su.SUTerminate.argtypes = []
su.SUTerminate.restype = None

su.SUModelCreate.argtypes = [POINTER(SURef)]
su.SUModelCreate.restype = c_int

su.SUModelCreateFromFile.argtypes = [POINTER(SURef), c_char_p]
su.SUModelCreateFromFile.restype = c_int

su.SUModelRelease.argtypes = [POINTER(SURef)]
su.SUModelRelease.restype = c_int

su.SUModelGetEntities.argtypes = [SURef, POINTER(SURef)]
su.SUModelGetEntities.restype = c_int

su.SUModelSetName.argtypes = [SURef, c_char_p]
su.SUModelSetName.restype = c_int

su.SUModelSetDescription.argtypes = [SURef, c_char_p]
su.SUModelSetDescription.restype = c_int

su.SUModelAddMaterials.argtypes = [SURef, c_size_t, POINTER(SURef)]
su.SUModelAddMaterials.restype = c_int

su.SUModelAddLayers.argtypes = [SURef, c_size_t, POINTER(SURef)]
su.SUModelAddLayers.restype = c_int

su.SUModelSaveToFile.argtypes = [SURef, c_char_p]
su.SUModelSaveToFile.restype = c_int

su.SUModelSaveToFileWithVersion.argtypes = [SURef, c_char_p, c_int]
su.SUModelSaveToFileWithVersion.restype = c_int

su.SUModelGetStatistics.argtypes = [SURef, POINTER(SUModelStatistics)]
su.SUModelGetStatistics.restype = c_int

su.SUMaterialCreate.argtypes = [POINTER(SURef)]
su.SUMaterialCreate.restype = c_int

su.SUMaterialSetName.argtypes = [SURef, c_char_p]
su.SUMaterialSetName.restype = c_int

su.SUMaterialSetColor.argtypes = [SURef, POINTER(SUColor)]
su.SUMaterialSetColor.restype = c_int

su.SULayerCreate.argtypes = [POINTER(SURef)]
su.SULayerCreate.restype = c_int

su.SULayerSetName.argtypes = [SURef, c_char_p]
su.SULayerSetName.restype = c_int

su.SUGroupCreate.argtypes = [POINTER(SURef)]
su.SUGroupCreate.restype = c_int

su.SUGroupSetName.argtypes = [SURef, c_char_p]
su.SUGroupSetName.restype = c_int

su.SUGroupGetEntities.argtypes = [SURef, POINTER(SURef)]
su.SUGroupGetEntities.restype = c_int

su.SUEntitiesAddGroup.argtypes = [SURef, SURef]
su.SUEntitiesAddGroup.restype = c_int

su.SUEntitiesFill.argtypes = [SURef, SURef, c_bool]
su.SUEntitiesFill.restype = c_int

su.SUDrawingElementSetLayer.argtypes = [SURef, SURef]
su.SUDrawingElementSetLayer.restype = c_int

su.SUDrawingElementSetMaterial.argtypes = [SURef, SURef]
su.SUDrawingElementSetMaterial.restype = c_int

su.SUGeometryInputCreate.argtypes = [POINTER(SURef)]
su.SUGeometryInputCreate.restype = c_int

su.SUGeometryInputRelease.argtypes = [POINTER(SURef)]
su.SUGeometryInputRelease.restype = c_int

su.SUGeometryInputSetVertices.argtypes = [SURef, c_size_t, POINTER(SUPoint3D)]
su.SUGeometryInputSetVertices.restype = c_int

su.SULoopInputCreate.argtypes = [POINTER(SURef)]
su.SULoopInputCreate.restype = c_int

su.SULoopInputAddVertexIndex.argtypes = [SURef, c_size_t]
su.SULoopInputAddVertexIndex.restype = c_int

su.SUGeometryInputAddFace.argtypes = [SURef, POINTER(SURef), POINTER(c_size_t)]
su.SUGeometryInputAddFace.restype = c_int

su.SUGeometryInputFaceSetFrontMaterial.argtypes = [SURef, c_size_t, POINTER(SUMaterialInput)]
su.SUGeometryInputFaceSetFrontMaterial.restype = c_int

su.SUGeometryInputFaceSetBackMaterial.argtypes = [SURef, c_size_t, POINTER(SUMaterialInput)]
su.SUGeometryInputFaceSetBackMaterial.restype = c_int

su.SUGeometryInputFaceSetLayer.argtypes = [SURef, c_size_t, SURef]
su.SUGeometryInputFaceSetLayer.restype = c_int

# Guide points for sources/receivers
su.SUGuidePointCreate.argtypes = [POINTER(SURef), POINTER(SUPoint3D)]
su.SUGuidePointCreate.restype = c_int

su.SUEntitiesAddGuidePoints.argtypes = [SURef, c_size_t, POINTER(SURef)]
su.SUEntitiesAddGuidePoints.restype = c_int

# Options manager to set display units to Meters
su.SUModelGetOptionsManager.argtypes = [SURef, POINTER(SURef)]
su.SUModelGetOptionsManager.restype = c_int

su.SUOptionsManagerGetOptionsProviderByName.argtypes = [SURef, c_char_p, POINTER(SURef)]
su.SUOptionsManagerGetOptionsProviderByName.restype = c_int

su.SUOptionsProviderSetValue.argtypes = [SURef, c_char_p, SURef]
su.SUOptionsProviderSetValue.restype = c_int

su.SUTypedValueCreate.argtypes = [POINTER(SURef)]
su.SUTypedValueCreate.restype = c_int

su.SUTypedValueRelease.argtypes = [POINTER(SURef)]
su.SUTypedValueRelease.restype = c_int

su.SUTypedValueSetInt32.argtypes = [SURef, c_int]
su.SUTypedValueSetInt32.restype = c_int


def set_model_units_meters(model):
    opts_mgr = SURef()
    if su.SUModelGetOptionsManager(model, byref(opts_mgr)) != 0:
        return
    provider = SURef()
    if su.SUOptionsManagerGetOptionsProviderByName(opts_mgr, b"UnitsOptions", byref(provider)) != 0:
        return
    # LengthFormat = 0 (Decimal), LengthUnit = 4 (Meters)
    for key, val in [(b"LengthFormat", 0), (b"LengthUnit", 4)]:
        tv = SURef()
        if su.SUTypedValueCreate(byref(tv)) == 0:
            su.SUTypedValueSetInt32(tv, val)
            su.SUOptionsProviderSetValue(provider, key, tv)
            su.SUTypedValueRelease(byref(tv))


def hex_to_sucolor(hex_str):
    h = hex_str.lstrip("#")
    return SUColor(int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16), 255)


def build_skp(geom_data, out_path, version=None):
    model = SURef()
    check(su.SUModelCreate(byref(model)), "SUModelCreate")
    su.SUModelSetName(model, "Aula Magna UTFSM v2.2".encode("utf-8"))
    su.SUModelSetDescription(
        model,
        "Modelo geométrico acústico Aula Magna UTFSM v2.2 (unidades en metros, Z arriba, normales hacia el interior).".encode("utf-8"),
    )
    set_model_units_meters(model)

    root_entities = SURef()
    check(su.SUModelGetEntities(model, byref(root_entities)), "SUModelGetEntities")

    vertices = geom_data["vertices"]
    faces = geom_data["faces"]
    materials_meta = geom_data["materials"]

    # Convert vertices to SketchUp inches
    su_verts = [
        SUPoint3D(v[0] * M_TO_INCH, v[1] * M_TO_INCH, v[2] * M_TO_INCH)
        for v in vertices
    ]

    mat_refs = {}
    layer_refs = {}
    mat_list = []
    layer_list = []

    for number, (mat_key, meta) in enumerate(materials_meta.items()):
        fs = [f["v"] for f in faces if f["material"] == mat_key]
        if not fs:
            continue
        group_name = f"{number:02d}_{mat_key}"

        # Create Material
        mref = SURef()
        check(su.SUMaterialCreate(byref(mref)), "SUMaterialCreate")
        check(su.SUMaterialSetName(mref, group_name.encode("utf-8")), "SUMaterialSetName")
        col = hex_to_sucolor(meta["color"])
        check(su.SUMaterialSetColor(mref, byref(col)), "SUMaterialSetColor")
        mat_refs[mat_key] = (group_name, mref, fs, meta["label"])
        mat_list.append(mref)

        # Create Layer / Tag
        lref = SURef()
        check(su.SULayerCreate(byref(lref)), "SULayerCreate")
        check(su.SULayerSetName(lref, group_name.encode("utf-8")), "SULayerSetName")
        layer_refs[mat_key] = lref
        layer_list.append(lref)

    if mat_list:
        mat_arr = (SURef * len(mat_list))(*mat_list)
        check(su.SUModelAddMaterials(model, len(mat_list), mat_arr), "SUModelAddMaterials")

    if layer_list:
        layer_arr = (SURef * len(layer_list))(*layer_list)
        check(su.SUModelAddLayers(model, len(layer_list), layer_arr), "SUModelAddLayers")

    # Populate each material family as a named Group assigned to its Layer & Material
    for mat_key, (group_name, mref, fs, label) in mat_refs.items():
        lref = layer_refs[mat_key]
        grp = SURef()
        check(su.SUGroupCreate(byref(grp)), "SUGroupCreate")
        check(su.SUEntitiesAddGroup(root_entities, grp), "SUEntitiesAddGroup")
        check(su.SUGroupSetName(grp, f"{group_name} ({label})".encode("utf-8")), "SUGroupSetName")
        su.SUDrawingElementSetLayer(grp, lref)

        grp_entities = SURef()
        check(su.SUGroupGetEntities(grp, byref(grp_entities)), "SUGroupGetEntities")

        used = sorted({idx for f in fs for idx in f})
        remap = {old_idx: new_idx for new_idx, old_idx in enumerate(used)}
        pts_arr = (SUPoint3D * len(used))(*(su_verts[idx] for idx in used))

        geom_in = SURef()
        check(su.SUGeometryInputCreate(byref(geom_in)), "SUGeometryInputCreate")
        check(su.SUGeometryInputSetVertices(geom_in, len(used), pts_arr), "SUGeometryInputSetVertices")

        mat_in = SUMaterialInput()
        mat_in.num_uv_coords = 0
        mat_in.material = mref

        for f in fs:
            loop = SURef()
            check(su.SULoopInputCreate(byref(loop)), "SULoopInputCreate")
            for v_idx in f:
                check(su.SULoopInputAddVertexIndex(loop, remap[v_idx]), "SULoopInputAddVertexIndex")
            face_idx = c_size_t(0)
            check(su.SUGeometryInputAddFace(geom_in, byref(loop), byref(face_idx)), "SUGeometryInputAddFace")
            check(su.SUGeometryInputFaceSetFrontMaterial(geom_in, face_idx.value, byref(mat_in)), "SetFrontMaterial")
            check(su.SUGeometryInputFaceSetBackMaterial(geom_in, face_idx.value, byref(mat_in)), "SetBackMaterial")
            check(su.SUGeometryInputFaceSetLayer(geom_in, face_idx.value, lref), "SetLayer")

        check(su.SUEntitiesFill(grp_entities, geom_in, True), "SUEntitiesFill")
        check(su.SUGeometryInputRelease(byref(geom_in)), "SUGeometryInputRelease")

    # Add measurement points (F1, F2, P1..P9) in their own Group & Tag
    points = geom_data.get("points", [])
    if points:
        pt_layer = SURef()
        check(su.SULayerCreate(byref(pt_layer)), "SULayerCreate points")
        check(su.SULayerSetName(pt_layer, b"99_puntos_medicion"), "SULayerSetName points")
        pt_layer_arr = (SURef * 1)(pt_layer)
        check(su.SUModelAddLayers(model, 1, pt_layer_arr), "SUModelAddLayers points")

        pt_grp = SURef()
        check(su.SUGroupCreate(byref(pt_grp)), "SUGroupCreate points")
        check(su.SUEntitiesAddGroup(root_entities, pt_grp), "SUEntitiesAddGroup points")
        check(su.SUGroupSetName(pt_grp, b"99_puntos_medicion (F1-F2, P1-P9)"), "SUGroupSetName points")
        su.SUDrawingElementSetLayer(pt_grp, pt_layer)

        pt_ents = SURef()
        check(su.SUGroupGetEntities(pt_grp, byref(pt_ents)), "SUGroupGetEntities points")
        gpts = []
        for p in points:
            xyz = p["xyz"]
            pt3d = SUPoint3D(xyz[0] * M_TO_INCH, xyz[1] * M_TO_INCH, xyz[2] * M_TO_INCH)
            gp = SURef()
            if su.SUGuidePointCreate(byref(gp), byref(pt3d)) == 0:
                gpts.append(gp)
        if gpts:
            gp_arr = (SURef * len(gpts))(*gpts)
            su.SUEntitiesAddGuidePoints(pt_ents, len(gpts), gp_arr)

    out_bytes = str(out_path).encode("utf-8")
    if version is None:
        check(su.SUModelSaveToFile(model, out_bytes), f"SUModelSaveToFile({out_path})")
    else:
        check(su.SUModelSaveToFileWithVersion(model, out_bytes, version), f"SUModelSaveToFileWithVersion({out_path})")

    check(su.SUModelRelease(byref(model)), "SUModelRelease")


def export_collada(geom_data, out_path):
    vertices = geom_data["vertices"]
    faces = geom_data["faces"]
    materials_meta = geom_data["materials"]

    effects_xml = []
    materials_xml = []
    geometries_xml = []
    nodes_xml = []

    flat_coords = " ".join(f"{v[0]} {v[1]} {v[2]}" for v in vertices)
    n_verts = len(vertices)

    for number, (mat_key, meta) in enumerate(materials_meta.items()):
        fs = [f["v"] for f in faces if f["material"] == mat_key]
        if not fs:
            continue
        gid = f"g_{number:02d}_{mat_key}"
        mid = f"mat_{number:02d}_{mat_key}"
        efid = f"fx_{number:02d}_{mat_key}"
        h = meta["color"].lstrip("#")
        r, g, b = int(h[0:2], 16) / 255.0, int(h[2:4], 16) / 255.0, int(h[4:6], 16) / 255.0

        effects_xml.append(f"""    <effect id="{efid}">
      <profile_COMMON>
        <technique sid="common">
          <lambert>
            <diffuse><color>{r:.4f} {g:.4f} {b:.4f} 1.0</color></diffuse>
          </lambert>
        </technique>
      </profile_COMMON>
    </effect>""")
        materials_xml.append(f"""    <material id="{mid}" name="{number:02d}_{mat_key}">
      <instance_effect url="#{efid}"/>
    </material>""")

        used = sorted({idx for f in fs for idx in f})
        remap = {old_idx: new_idx for new_idx, old_idx in enumerate(used)}
        coords_str = " ".join(f"{vertices[idx][0]} {vertices[idx][1]} {vertices[idx][2]}" for idx in used)
        indices_str = " ".join(f"{remap[f[0]]} {remap[f[1]]} {remap[f[2]]}" for f in fs)

        geometries_xml.append(f"""    <geometry id="{gid}_mesh" name="{number:02d}_{mat_key}">
      <mesh>
        <source id="{gid}_pos">
          <float_array id="{gid}_pos_arr" count="{len(used)*3}">{coords_str}</float_array>
          <technique_common>
            <accessor source="#{gid}_pos_arr" count="{len(used)}" stride="3">
              <param name="X" type="float"/>
              <param name="Y" type="float"/>
              <param name="Z" type="float"/>
            </accessor>
          </technique_common>
        </source>
        <vertices id="{gid}_verts">
          <input semantic="POSITION" source="#{gid}_pos"/>
        </vertices>
        <triangles material="{mid}" count="{len(fs)}">
          <input semantic="VERTEX" source="#{gid}_verts" offset="0"/>
          <p>{indices_str}</p>
        </triangles>
      </mesh>
    </geometry>""")

        nodes_xml.append(f"""      <node id="{gid}_node" name="{number:02d}_{mat_key}" type="NODE">
        <instance_geometry url="#{gid}_mesh">
          <bind_material>
            <technique_common>
              <instance_material symbol="{mid}" target="#{mid}"/>
            </technique_common>
          </bind_material>
        </instance_geometry>
      </node>""")

    newline = "\n"
    xml = f"""<?xml version="1.0" encoding="utf-8"?>
<COLLADA xmlns="http://www.collada.org/2005/11/COLLADASchema" version="1.4.1">
  <asset>
    <unit name="meter" meter="1"/>
    <up_axis>Z_UP</up_axis>
  </asset>
  <library_effects>
{newline.join(effects_xml)}
  </library_effects>
  <library_materials>
{newline.join(materials_xml)}
  </library_materials>
  <library_geometries>
{newline.join(geometries_xml)}
  </library_geometries>
  <library_visual_scenes>
    <visual_scene id="Scene" name="Aula_Magna_UTFSM_v2_2">
{newline.join(nodes_xml)}
    </visual_scene>
  </library_visual_scenes>
  <scene>
    <instance_visual_scene url="#Scene"/>
  </scene>
</COLLADA>
"""
    out_path.write_text(xml, encoding="utf-8")


su.SUModelGetVersion.argtypes = [SURef, POINTER(c_int), POINTER(c_int), POINTER(c_int)]
su.SUModelGetVersion.restype = c_int
su.SUModelGetUnits.argtypes = [SURef, POINTER(c_int)]
su.SUModelGetUnits.restype = c_int
su.SUModelGetNumMaterials.argtypes = [SURef, POINTER(c_size_t)]
su.SUModelGetNumMaterials.restype = c_int
su.SUModelGetNumLayers.argtypes = [SURef, POINTER(c_size_t)]
su.SUModelGetNumLayers.restype = c_int
su.SUEntitiesGetNumGroups.argtypes = [SURef, POINTER(c_size_t)]
su.SUEntitiesGetNumGroups.restype = c_int
su.SUEntitiesGetGroups.argtypes = [SURef, c_size_t, POINTER(SURef), POINTER(c_size_t)]
su.SUEntitiesGetGroups.restype = c_int
su.SUEntitiesGetNumFaces.argtypes = [SURef, POINTER(c_size_t)]
su.SUEntitiesGetNumFaces.restype = c_int
su.SUEntitiesGetNumGuidePoints.argtypes = [SURef, POINTER(c_size_t)]
su.SUEntitiesGetNumGuidePoints.restype = c_int


class SUBoundingBox3D(Structure):
    _fields_ = [("min_point", SUPoint3D), ("max_point", SUPoint3D)]


su.SUEntitiesGetBoundingBox.argtypes = [SURef, POINTER(SUBoundingBox3D)]
su.SUEntitiesGetBoundingBox.restype = c_int


def verify_skp(skp_path):
    model = SURef()
    check(su.SUModelCreateFromFile(byref(model), str(skp_path).encode("utf-8")), f"Load {skp_path}")
    major, minor, build = c_int(0), c_int(0), c_int(0)
    su.SUModelGetVersion(model, byref(major), byref(minor), byref(build))
    units = c_int(0)
    su.SUModelGetUnits(model, byref(units))
    n_mats = c_size_t(0)
    su.SUModelGetNumMaterials(model, byref(n_mats))
    n_layers = c_size_t(0)
    su.SUModelGetNumLayers(model, byref(n_layers))

    ents = SURef()
    su.SUModelGetEntities(model, byref(ents))
    bbox = SUBoundingBox3D()
    su.SUEntitiesGetBoundingBox(ents, byref(bbox))
    n_groups = c_size_t(0)
    su.SUEntitiesGetNumGroups(ents, byref(n_groups))
    grps = (SURef * n_groups.value)()
    copied = c_size_t(0)
    su.SUEntitiesGetGroups(ents, n_groups.value, grps, byref(copied))

    total_faces = 0
    total_gpts = 0
    for i in range(n_groups.value):
        g_ents = SURef()
        su.SUGroupGetEntities(grps[i], byref(g_ents))
        nf = c_size_t(0)
        su.SUEntitiesGetNumFaces(g_ents, byref(nf))
        total_faces += nf.value
        ngp = c_size_t(0)
        su.SUEntitiesGetNumGuidePoints(g_ents, byref(ngp))
        total_gpts += ngp.value

    su.SUModelRelease(byref(model))
    return {
        "file": skp_path.name,
        "size_bytes": skp_path.stat().st_size,
        "skp_version": f"{major.value}.{minor.value}.{build.value}",
        "units_enum": units.value,  # 4 = SUModelUnits_Meters
        "materials": n_mats.value,
        "layers_tags": n_layers.value,
        "groups": n_groups.value,
        "total_faces": total_faces,
        "guide_points": total_gpts,
        "bounds_m": [
            [
                round(bbox.min_point.x / M_TO_INCH, 4),
                round(bbox.min_point.y / M_TO_INCH, 4),
                round(bbox.min_point.z / M_TO_INCH, 4),
            ],
            [
                round(bbox.max_point.x / M_TO_INCH, 4),
                round(bbox.max_point.y / M_TO_INCH, 4),
                round(bbox.max_point.z / M_TO_INCH, 4),
            ],
        ],
    }


def main():
    geom_data = json.loads((BASE / "geometria.json").read_text(encoding="utf-8"))
    su.SUInitialize()
    try:
        skp_v22 = BASE / "aula-magna-v2_2.skp"
        skp_main = BASE / "aula-magna.skp"
        skp_2017 = BASE / "aula-magna-v2_2-su2017.skp"

        # Save default current version SKP
        build_skp(geom_data, skp_v22, version=None)
        build_skp(geom_data, skp_main, version=None)
        # SUModelVersion_SU2017 = 10 (compatible with SketchUp Make 2017 and all newer versions)
        build_skp(geom_data, skp_2017, version=10)

        verifications = [verify_skp(p) for p in (skp_v22, skp_main, skp_2017)]
    finally:
        su.SUTerminate()

    dae_path = BASE / "aula-magna-v2_2.dae"
    export_collada(geom_data, dae_path)
    print(json.dumps({"skp_files": verifications, "dae_size_bytes": dae_path.stat().st_size}, indent=2))


if __name__ == "__main__":
    main()
