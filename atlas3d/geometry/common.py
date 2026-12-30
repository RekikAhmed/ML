"""Chemins, sources figées et accès au cache de maillages.

Repère commun : +X = gauche du patient, +Y = postérieur, +Z = crânial. Unité : mm.
Le cache reste hors Git : variable ATLAS_CACHE (défaut : ~/.cache/atlas3d).
"""
import hashlib, json, os
from functools import lru_cache
from pathlib import Path
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
CACHE = Path(os.environ.get("ATLAS_CACHE", Path.home() / ".cache/atlas3d"))
SOURCES = ("bp3d", "zanatomy", "hubmap_f", "hubmap_m")


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def save(source, meshes):
    """meshes : {nom: (V mm, F)} -> un seul fichier npz indexé."""
    names = sorted(meshes)
    v = [np.asarray(meshes[n][0], "f8").reshape(-1, 3) for n in names]
    f = [np.asarray(meshes[n][1], "i4").reshape(-1, 3) for n in names]
    CACHE.mkdir(parents=True, exist_ok=True)
    np.savez(CACHE / f"{source}.npz", names=np.array(names),
             vo=np.cumsum([0] + [len(x) for x in v]), fo=np.cumsum([0] + [len(x) for x in f]),
             v=np.concatenate(v), f=np.concatenate(f))
    (CACHE / f"{source}.sha256").write_text(content_hash(source))


def content_hash(source):
    """Empreinte du contenu (et non du fichier, dont l'horodatage varie)."""
    h = hashlib.sha256(); d = np.load(CACHE / f"{source}.npz")
    for k in ("names", "vo", "fo", "v", "f"):
        h.update(d[k].tobytes())
    return h.hexdigest()


@lru_cache(None)
def _open(source):
    p = CACHE / f"{source}.npz"
    if not p.exists():
        raise FileNotFoundError(f"{p} : lancer d'abord geometry/import_*.py (voir README)")
    d = np.load(p)
    d = {k: d[k] for k in d.files}
    d["idx"] = {n: i for i, n in enumerate(d["names"].tolist())}
    return d


def names(source):
    return list(_open(source)["idx"])


@lru_cache(None)
def concepts():
    """BodyParts3D : nom de concept -> liste de fichiers élémentaires, avec l'archive d'origine."""
    return json.loads((CACHE / "bp3d_concepts.json").read_text())


@lru_cache(4096)
def mesh(source, name):
    """Maillage (V, F). Pour bp3d, un nom de concept réunit tous ses éléments."""
    d = _open(source)
    parts = concepts()[name]["elements"] if source == "bp3d" and name not in d["idx"] else [name]
    V, F, n = [], [], 0
    for p in parts:
        i = d["idx"][p]
        v = d["v"][d["vo"][i]:d["vo"][i + 1]]
        f = d["f"][d["fo"][i]:d["fo"][i + 1]]
        V.append(v); F.append(f + n); n += len(v)
    return np.concatenate(V), np.concatenate(F)


def fingerprint(write=False):
    """Empreinte de tout ce qui détermine les résultats : fiches, tests, code de mesure."""
    h = hashlib.sha256()
    for p in sorted([*(ROOT / "data/structures").glob("*.json"), *(ROOT / "data" / n for n in ("registry.json", "mandatory_relations.json", "dimension_checks.json")),
                     *(ROOT / "geometry" / n for n in ("measure.py", "run_checks.py", "common.py"))]):
        h.update(p.name.encode() + p.read_bytes())
    # maillages : empreintes du cache s'il est là, sinon celles enregistrées avec les rapports
    rec = ROOT / "reports/meshes.json"
    now = {s: (CACHE / f"{s}.sha256").read_text() for s in SOURCES if (CACHE / f"{s}.sha256").exists()}
    if write:
        rec.write_text(json.dumps(now, indent=0))
    h.update(json.dumps({**json.loads(rec.read_text()), **now}, sort_keys=True).encode())
    return h.hexdigest()
