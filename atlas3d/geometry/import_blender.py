"""Z-Anatomy (.blend) et HuBMAP (.glb) vers le cache, avec modificateurs et courbes évalués.

Usage : python geometry/import_blender.py zanatomy Startup.blend
        python geometry/import_blender.py hubmap_f DOSSIER_VH_Female [v1.2]
"""
import sys
from pathlib import Path
import bpy
import numpy as np
from common import save


def grab(o, dg):
    e = o.evaluated_get(dg)
    try:
        m = e.to_mesh()
    except RuntimeError:
        return None
    m.calc_loop_triangles()
    if not len(m.loop_triangles):
        e.to_mesh_clear(); return None
    v = np.empty(len(m.vertices) * 3, "f4"); m.vertices.foreach_get("co", v)
    f = np.empty(len(m.loop_triangles) * 3, "i4"); m.loop_triangles.foreach_get("vertices", f)
    M = np.array(o.matrix_world); f = f.reshape(-1, 3)
    if np.linalg.det(M[:3, :3]) < 0:
        f = f[:, ::-1]  # objet miroir : conserver l'orientation des faces
    v = (v.reshape(-1, 3) @ M[:3, :3].T + M[:3, 3]) * 1000
    e.to_mesh_clear()
    return v, f.copy()


def main():
    src, path = sys.argv[1], sys.argv[2]; out = {}
    if src == "zanatomy":
        bpy.ops.wm.open_mainfile(filepath=path, use_scripts=False, load_ui=False)
        dg = bpy.context.evaluated_depsgraph_get()
        for o in bpy.data.objects:
            # suffixes .j/.t/.g : traits de légende, textes et groupes, pas de l'anatomie
            if o.type in ("MESH", "CURVE") and not o.name.endswith((".j", ".t", ".g")):
                r = grab(o, dg)
                if r:
                    out[o.name.strip()] = r
    else:
        for f in sorted((Path(path) / (sys.argv[3] if len(sys.argv) > 3 else "v1.2")).glob("*.glb")):
            bpy.ops.wm.read_factory_settings(use_empty=True)
            bpy.ops.import_scene.gltf(filepath=str(f))
            dg = bpy.context.evaluated_depsgraph_get()
            for o in bpy.data.objects:
                if o.type == "MESH":
                    r = grab(o, dg)
                    if r:
                        out[f"{f.stem}/{o.name}"] = r
    save(src, out)
    print(src, len(out), "maillages")


main()
