"""Contrôle des fiches : schéma, registre, planches, TA2, maillages, sections manquantes déclarées.

Usage : python geometry/validate_data.py [id ...]
"""
import json, sys
from functools import lru_cache
import jsonschema
from common import CACHE, ROOT, concepts, names

SECTIONS = ["description", "dimensions", "relations", "origin", "path", "termination", "arterial", "venous",
            "lymphatic", "nerve", "variants", "surgicalRisks"]


@lru_cache(None)
def load(name):
    return json.loads((ROOT / "data" / name).read_text())


def registry():
    return {r["id"]: r for r in load("registry.json")}


def structures():
    return {p.stem: json.loads(p.read_text()) for p in sorted((ROOT / "data/structures").glob("*.json"))}


def refs(o):
    if isinstance(o, dict):
        for k, v in o.items():
            if k == "refs":
                yield from v
            else:
                yield from refs(v)
    elif isinstance(o, list):
        for v in o:
            yield from refs(v)


def check(sid, s):
    """Liste des erreurs d'une fiche (vide = conforme)."""
    reg, err = registry(), []
    schema = json.loads((ROOT / "schemas/structure.schema.json").read_text())
    for e in jsonschema.Draft202012Validator(schema).iter_errors(s):
        err.append(f"schéma {'/'.join(map(str, e.absolute_path))} : {e.message[:160]}")
    if err:
        return err
    if sid not in reg or s["id"] != sid:
        return [f"identifiant hors registre : {sid}"]
    r = reg[sid]
    plates = {(p["plate"], p["page"]) for p in load("plates.json")}
    for x in list(refs(s)) + [dict(type="atlas", **p) for p in s["plates"]]:
        if x["type"] == "atlas" and (x["plate"], x["page"]) not in plates:
            err.append(f"planche/page incohérente : {x['plate']}/{x['page']}")
    ta = {t["id"] for t in load("ta2.json")}
    if s["ta2"] is not None and s["ta2"] not in ta:
        err.append(f"TA2 inconnu : {s['ta2']}")
    if (s["ta2"] is None) != ("ta2" in s["undocumented"]):
        err.append("ta2 nul mais non déclaré (ou l'inverse)")
    for k in SECTIONS:
        v = s[k]; empty = not (any(v.values()) if isinstance(v, dict) else v)
        declared = k in s["undocumented"] or k in s["notApplicable"]
        if empty != declared:
            err.append(f"section {k} : {'vide non déclarée' if empty else 'remplie mais déclarée absente'}")
    for d, L in s["relations"].items():
        for x in L:
            if x["target"] not in reg:
                err.append(f"rapport {d} : cible hors registre {x['target']}")
    for f in (f for k in SECTIONS for f in (s[k] if isinstance(s[k], list) else [])):
        for t in f.get("targets", []):
            if t not in reg:
                err.append(f"cible hors registre {t}")
    for m in s["meshes"]:
        if set(m["objects"]) - set(r["sides"]):
            err.append(f"côtés du maillage {sorted(m['objects'])} incompatibles avec {r['sides']}")
        if r["sex"] not in ("both", m["model"]):
            err.append(f"modèle {m['model']} pour une structure {r['sex']}")
        if (CACHE / f"{m['source']}.npz").exists():
            known = set(names(m["source"])) | (set(concepts()) if m["source"] == "bp3d" else set())
            err += [f"objet absent de {m['source']} : {o}" for L in m["objects"].values() for o in L if o not in known]
    return err


if __name__ == "__main__":
    S = structures(); ids = sys.argv[1:] or list(S); bad = 0
    for i in ids:
        e = check(i, S[i]) if i in S else ["fiche absente"]
        bad += bool(e)
        for x in e:
            print(i, "|", x)
    print(f"{len(ids) - bad}/{len(ids)} fiches conformes")
    sys.exit(bool(bad))
