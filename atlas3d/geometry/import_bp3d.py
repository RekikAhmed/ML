"""BodyParts3D 4.0 : lit les archives PART-OF et IS-A, vérifie leur empreinte, écrit le cache.

Usage : python geometry/import_bp3d.py DOSSIER
DOSSIER contient partof.zip, isa.zip, partof_element_parts.txt, isa_element_parts.txt
"""
import collections, json, sys, zipfile
from pathlib import Path
import numpy as np
from common import CACHE, save, sha256

SHA = {"partof.zip": "1fba9424c85fafa28ccebf939fd4a6b36cce216f51ae5936f790b0419cccee11",
       "isa.zip": "ac7d9ab0b3d75b4c75445f0f39e3782f309bbb321d2191f449773107ae504793"}


def read_obj(raw):
    V, F = [], []
    for l in raw.decode("ascii", "replace").splitlines():
        if l.startswith("v "):
            V.append([float(x) for x in l.split()[1:4]])
        elif l.startswith("f "):
            i = [int(x.split("/")[0]) - 1 for x in l.split()[1:]]
            F += [(i[0], i[k], i[k + 1]) for k in range(1, len(i) - 1)]
    return np.array(V), np.array(F)


def main(d):
    d = Path(d); meshes, con, diff = {}, {}, []
    for tree in ("partof", "isa"):
        z = d / f"{tree}.zip"
        got = sha256(z)
        if got != SHA[z.name]:
            sys.exit(f"Empreinte inattendue pour {z} : {got}")
        zf = zipfile.ZipFile(z)
        for n in zf.namelist():
            if n.endswith(".obj"):
                k = Path(n).stem; raw = zf.read(n)
                if k in meshes:
                    continue  # même identifiant FJ dans les deux arbres
                meshes[k] = read_obj(raw)
        el = collections.defaultdict(list); fma = {}
        for l in (d / f"{tree}_element_parts.txt").read_text().splitlines()[1:]:
            f, name, e = l.split("\t")[:3]
            el[name.strip()].append(e.strip()); fma[name.strip()] = f
        for name, es in el.items():
            es = sorted(set(es) & set(meshes))
            if not es:
                continue
            if name in con and con[name]["elements"] != es:
                diff.append(name)
                con[f"{name} [isa]"] = dict(fma=fma[name], tree=tree, elements=es)
            elif name not in con:
                con[name] = dict(fma=fma[name], tree=tree, elements=es)
    save("bp3d", meshes)
    (CACHE / "bp3d_concepts.json").write_text(json.dumps(con, ensure_ascii=False, indent=0))
    print(len(meshes), "éléments ;", len(con), "concepts ;", len(diff), "concepts différents selon l'arbre")


main(sys.argv[1])
