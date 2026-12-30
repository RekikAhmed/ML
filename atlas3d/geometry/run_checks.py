"""Exécute tous les contrôles géométriques et écrit reports/checks.json et reports/checks.md.

Familles : rapports obligatoires, rapports des fiches, latéralité, continuité vasculaire,
maillages fermés, dimensions publiées, interpénétration.
"""
import collections, itertools, json, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np
import measure as m
from common import ROOT, fingerprint
from validate_data import registry, structures

REG, STR = registry(), structures()
OPP = {"R": "L", "L": "R"}


def objs(sid, model, side):
    """(source, objets) d'une structure ; None si absente du modèle ou de ce côté."""
    for e in STR.get(sid, {}).get("meshes", []):
        if e["model"] == model and side in e["objects"]:
            return e["source"], tuple(e["objects"][side])


def sides(sid):
    return REG[sid]["sides"]


def sources(*k):
    return sorted({x[0] for x in k})


def res(fam, rid, label, model, verdict, detail, refs, src=(), **kw):
    return dict(family=fam, id=rid, label=label, model=model, result=verdict, detail=detail, refs=refs, sources=list(src), **kw)


MIXED = "sources 3D différentes : recalage global trop imprécis (5 à 11 mm sur les organes, data/registration.json)"


def fmt(r):
    if not r["n"]:
        return "aucun recouvrement en projection"
    return f"centres {r['centre']:.1f} mm, surfaces {r['gap']:.1f} mm, {100 * r['share']:.0f} % de {r['n']} mailles"


def pick(expr, model, side):
    """« x|y » : première présente ; « x+y » : réunion (même source)."""
    if "+" in expr:
        P = [p for p in (pick(e, model, side) for e in expr.split("+")) if p]
        return (P[0][0], sum((p[1] for p in P if p[0] == P[0][0]), ())) if P else None
    for sid in expr.split("|"):
        if REG[sid]["sex"] in ("both", model):
            o = objs(sid, model, side if side in sides(sid) else "M")
            if o:
                return o


def mandatory(job):
    r, model, side = job
    sa, sb = r.get("sideA", side), r.get("sideB", side)
    a, b = pick(r["a"], model, sa), pick(r["b"], model, sb)
    tag = r.get("sideB") or r.get("sideA") or side
    arg = ("Rapport obligatoire", r["id"], r["label"] + (f" ({'droite' if tag == 'R' else 'gauche'})" if side else ""), model)
    if not a or not b:
        miss = " et ".join(e for e, x in ((r["a"], a), (r["b"], b)) if not x)
        return res(*arg, "non testable", f"absent du modèle : {miss}", r["refs"], side=tag)
    kw = dict(src=sources(a, b), side=tag)
    if a[0] != b[0]:
        return res(*arg, "non testable", MIXED, r["refs"], **kw)
    if r["kind"] == "contact":
        d, _ = m.distance(a, b)
        return res(*arg, m.verdict_contact(d), f"distance minimale {d:.1f} mm", r["refs"], **kw)
    if r["kind"] == "order":
        o = m.order(a, b, r["direction"])
        P = [x["depth"] for x in (m.penetration(a, b), m.penetration(b, a)) if x]
        d = max(P) if P else None
        t = " ; interpénétration non mesurable (maillages ouverts)" if d is None else f" ; les maillages se pénètrent de {d:.1f} mm, à corriger" if d > 1 else ""
        v = m.verdict_order(o)
        if v == "conforme" and d and d > 1:
            v = "ordre conforme, pénétration"
        return res(*arg, v, fmt(o) + t, r["refs"], penetration=d, **kw)
    if r["kind"] == "crossing":
        d, p = m.distance(a, b)
        o = m.order(a, b, r["direction"], near=(p, 25))
        v = m.verdict_order(o)
        if v == "conforme" and o["gap"] < -1:
            v = "non concluant"  # surfaces qui s'interpénètrent au croisement
        if not o["n"] and d > 5:
            v = "échec"  # les deux structures ne se croisent pas
        return res(*arg, v, f"distance minimale {d:.1f} mm ; à 25 mm du croisement : {fmt(o)}", r["refs"], **kw)
    # hile : tranche sagittale de 10 mm centrée sur le bord médial du rein
    k = objs("kidney", model, side)
    if not k or k[0] != a[0]:
        return res(*arg, "non testable", "rein absent de cette source", r["refs"], note=r["note"], **kw)
    x = np.abs(m.cloud(*k)[:, 0]).min()
    ya, yb = [], []
    for c, out in ((a, ya), (b, yb)):
        P = m.cloud(*c); z = m.cloud(*k)[:, 2]
        out += list(P[(np.abs(np.abs(P[:, 0]) - x) < 5) & (P[:, 2] > z.min()) & (P[:, 2] < z.max())][:, 1])
    if min(len(ya), len(yb)) < 30:
        return res(*arg, "non concluant", "une des structures n'atteint pas la tranche du hile", r["refs"], note=r["note"], **kw)
    d = float(np.median(yb) - np.median(ya))
    return res(*arg, "conforme" if d > 2 else "échec" if d < -2 else "non concluant", f"écart antéro-postérieur médian {d:.1f} mm au bord du hile", r["refs"], note=r["note"], **kw)


def sheet_relation(job):
    a, d, x, model, sa, sb = job
    A, B = objs(a, model, sa), objs(x["target"], model, sb)
    o = m.order(A, B, d) if A[0] == B[0] else None
    fr = dict(anterior="en avant de", posterior="en arrière de", superior="au-dessus de", inferior="au-dessous de", medial="médial à", lateral="latéral à")
    n = lambda s, c: REG[s]["nameFr"] + {"R": " (D)", "L": " (G)", "M": ""}[c]
    v = m.verdict_order(o) if o else "non testable"
    t = fmt(o) if o else MIXED
    if v == "échec":
        # les longues structures ne se comparent qu'au voisinage : un désaccord global mais un accord local n'est pas un échec
        dist, p = m.distance(A, B); q = m.order(A, B, d, near=(p, 25))
        t += f" ; à 25 mm du point le plus proche : {fmt(q)}"
        if m.verdict_order(q) == "conforme":
            v = "non concluant"
    return res("Rapport de fiche", f"{a}.{d}.{x['target']}", f"{n(x['target'], sb)} {fr[d]} {n(a, sa)}", model, v, t, x["refs"],
               src=sources(A, B), evidence=x["evidence"], side=sa)


def link(job):
    """Continuité : un vaisseau touche son parent ou son récepteur."""
    a, b, model, sa, refs, sect = job
    A = objs(a, model, sa)
    cand = [objs(b, model, s) for s in ([sa] if sa in sides(b) else sides(b)) if objs(b, model, s)]
    same = [B for B in cand if B[0] == A[0]]
    if not same:
        return res("Continuité vasculaire", f"{a}.{sect}.{b}.{sa}", f"{REG[a]['nameFr']} ({sa}) relié à {REG[b]['nameFr']}", model, "non testable", MIXED, refs, src=sources(A, *cand), side=sa)
    d = min(m.distance(A, B)[0] for B in same)
    return res("Continuité vasculaire", f"{a}.{sect}.{b}.{sa}", f"{REG[a]['nameFr']} ({sa}) relié à {REG[b]['nameFr']}", model,
               m.verdict_contact(d), f"distance minimale {d:.1f} mm", refs, src=sources(A, *cand), side=sa)


# côté attribué d'après la position, contre le nom du fichier source : le test de latéralité serait circulaire
REASSIGNED = {("round-ligament-uterus", "female")}


def single(job):
    sid, model, side = job; o = objs(sid, model, side); out = []; name = REG[sid]["nameFr"]
    P = m.cloud(*o); x = P[:, 0]
    if side in "RL":
        sh = float((x > 0).mean() if side == "L" else (x < 0).mean())
        ok = np.sign(x.mean()) == (1 if side == "L" else -1)
        circ = (sid, model) in REASSIGNED
        out.append(res("Latéralité", f"{sid}.{side}", f"{name} ({side})", model, "non testable" if circ else "conforme" if ok else "échec",
                       f"x moyen {x.mean():.0f} mm, {100 * sh:.0f} % du bon côté" + (" ; côté attribué d'après la position, nom source inversé" if circ else ""), [], src=[o[0]], side=side))
    c, t = m.closed(*o)
    out.append(res("Maillage fermé", f"{sid}.{side}", f"{name} ({side})", model, "conforme" if c == t else "échec", f"{c}/{t} objets fermés", [], src=[o[0]], side=side))
    e = m.extent(*o)
    ext = dict(id=sid, model=model, side=side, source=o[0], **{k: v if v is None or isinstance(v, bool) else round(float(v), 1) for k, v in e.items()}, area=round(float(m.solid(*o).area), 0),
               lo=[round(float(v), 1) for v in P.min(0)], hi=[round(float(v), 1) for v in P.max(0)])
    return out, ext


def dimension(d, ext):
    """d : ligne de data/dimension_checks.json ; plage acceptée = publiée."""
    v = ext.get(d["measure"])
    arg = ("Dimension", f"{d['id']}.{d['measure']}.{ext['side']}", f"{REG[d['id']]['nameFr']} ({ext['side']}) : {d['label']}", ext["model"])
    if v is None:
        return res(*arg, "non testable", "volume impossible : maillage ouvert", d["refs"], src=[ext["source"]], side=ext["side"])
    top = d["max"]
    ok = d["min"] <= v and (top is None or v <= top)
    return res(*arg, "conforme" if ok else "non concluant" if d.get("soft") else "échec", f"{v} {d['unit']} ; publié {d['min']} " + (f"à {top}" if top else "au minimum"), d["refs"], src=[ext["source"]], side=ext["side"], note=d.get("note"))


def overlap(job):
    (a, sa), (b, sb), model = job; A, B = objs(a, model, sa), objs(b, model, sb)
    p, q = m.penetration(A, B), m.penetration(B, A)
    k = [x for x in (p, q) if x]
    n = f"{REG[a]['nameFr']} ({sa}) / {REG[b]['nameFr']} ({sb})"
    if not k:
        return res("Interpénétration", f"{a}.{sa}/{b}.{sb}", n, model, "non testable", "les deux maillages sont ouverts", [], src=sources(A, B))
    d = max(x["depth"] for x in k); s = max(x["share"] for x in k)
    v = "conforme" if d <= 2 else "échec" if d > 5 else "non concluant"
    one = "" if len(k) == 2 else " ; un seul sens mesuré (un maillage ouvert)"
    return res("Interpénétration", f"{a}.{sa}/{b}.{sb}", n, model, v, f"profondeur {d:.1f} mm, {100 * s:.0f} % de la surface{one}", [], src=sources(A, B))


# organes pleins ou creux qui ne doivent pas se pénétrer ; les vaisseaux entrent normalement dans leurs organes
SOLID = ["kidney", "adrenal-gland", "liver", "spleen", "pancreas", "stomach", "duodenum", "gallbladder", "urinary-bladder", "prostate",
         "uterus", "rectum", "ascending-colon", "descending-colon", "transverse-colon", "sigmoid-colon", "psoas-major", "quadratus-lumborum",
         "abdominal-aorta", "inferior-vena-cava", "vertebra-l1", "vertebra-l2", "vertebra-l3", "vertebra-l4", "vertebra-l5", "ureter", "vagina", "ovary", "caecum"]
# contiguïté normale (même tube digestif, abouchement)
JOINED = {frozenset(p) for p in [("stomach", "duodenum"), ("ureter", "urinary-bladder"), ("ascending-colon", "transverse-colon"), ("transverse-colon", "descending-colon"),
          ("descending-colon", "sigmoid-colon"), ("sigmoid-colon", "rectum"), ("urinary-bladder", "prostate"), ("uterus", "vagina"), ("caecum", "ascending-colon"), ("kidney", "ureter")]}


def main():
    present = [(s, mo, sd) for s in STR for mo in ("male", "female") for sd in sides(s) if objs(s, mo, sd)]
    J = []
    for r in json.loads((ROOT / "data/mandatory_relations.json").read_text()):
        for mo in ("male", "female"):
            if any(all(REG[s]["sex"] in ("both", mo) for s in c) for c in itertools.product(*[r[k].replace("+", "|").split("|") for k in "ab"])):
                J += [(mandatory, (r, mo, sd)) for sd in ([None] if "sideA" in r or "sideB" in r else "RL")]
    seen = set()
    for s, x in STR.items():
        for d, L in x["relations"].items():
            for y in L:
                for mo in ("male", "female"):
                    if y.get("sex", mo) != mo:
                        continue
                    for sa in sides(s):
                        if y.get("side", sa) != sa and sa != "M":
                            continue
                        t = y["target"]
                        sb = sa if sa in sides(t) else None
                        for sb in ([sb] if sb else [y["side"]] if y.get("side") in sides(t) else sides(t)):
                            if d in ("medial", "lateral") and sa == "M":
                                continue
                            k = (s, d, t, mo, sa, sb)
                            if k not in seen and objs(s, mo, sa) and objs(t, mo, sb):
                                seen.add(k); J.append((sheet_relation, (s, d, y, mo, sa, sb)))
        if REG[s]["system"] in ("artery", "vein"):
            for sect in ("origin", "termination"):
                for f in x[sect]:
                    for t in f.get("targets", []):
                        if REG[t]["system"] not in ("artery", "vein"):
                            continue
                        for mo in ("male", "female"):
                            for sa in sides(s):
                                if f.get("side", sa) == sa and f.get("sex", mo) == mo and objs(s, mo, sa) and any(objs(t, mo, q) for q in ([sa] if sa in sides(t) else sides(t))):
                                    k = (s, t, mo, sa)
                                    if k not in seen:
                                        seen.add(k); J.append((link, (s, t, mo, sa, f["refs"], sect)))
    for mo in ("male", "female"):
        P = [(s, sd) for s, m2, sd in present if m2 == mo and s in SOLID]
        for p, q in itertools.combinations(P, 2):
            if p[0] == q[0] or frozenset((p[0], q[0])) in JOINED or (p[0].startswith("vertebra") and q[0].startswith("vertebra")):
                continue
            J.append((overlap, (p, q, mo)))
    J.sort(key=lambda j: j[0].__name__)
    with ProcessPoolExecutor(4) as ex:
        S = list(ex.map(single, present, chunksize=8))
        R = list(ex.map(_run, J, chunksize=16))
    E = [e for _, e in S]
    R = [r for r in R if r] + [r for rs, _ in S for r in rs]
    p = ROOT / "data/dimension_checks.json"
    for d in json.loads(p.read_text()) if p.exists() else []:
        R += [dimension(d, e) for e in E if e["id"] == d["id"] and d.get("sex", e["model"]) == e["model"] and d.get("side", e["side"]) == e["side"]]
    R.sort(key=lambda r: (r["family"], r["id"], r["model"]))
    (ROOT / "reports/checks.json").write_text(json.dumps(R, ensure_ascii=False, indent=0))
    (ROOT / "reports/extents.json").write_text(json.dumps(E, ensure_ascii=False, indent=0))
    (ROOT / "reports/fingerprint.txt").write_text(fingerprint(write=True) + "\n")
    c = collections.Counter((r["family"], r["model"], r["result"]) for r in R)
    for k, v in sorted(c.items()):
        print(*k, v, sep=" | ")


def _run(j):
    f, a = j
    if f is overlap:  # tri rapide par boîtes englobantes
        (p, sp), (q, sq), mo = a; A, B = m.cloud(*objs(p, mo, sp)), m.cloud(*objs(q, mo, sq))
        if objs(p, mo, sp)[0] != objs(q, mo, sq)[0]:
            return None
        if (A.min(0) > B.max(0)).any() or (B.min(0) > A.max(0)).any():
            return None
    return f(a)


if __name__ == "__main__":
    main()
