"""Fiches, références et anomalies."""
import collections, json
import pytest
from common import CACHE, ROOT, fingerprint, mesh, names
from report import key
from validate_data import check, refs, registry, structures

REG, STR = registry(), structures()
CHECKS = json.loads((ROOT / "reports/checks.json").read_text())


def test_every_structure_has_a_sheet():
    assert set(REG) == set(STR)


@pytest.mark.parametrize("sid", list(REG))
def test_sheet(sid):
    assert check(sid, STR[sid]) == []


def test_one_doi_per_pmid():
    d = collections.defaultdict(set)
    for s in STR.values():
        for r in refs(s):
            if r["type"] == "article":
                d[r["pmid"]].add(r.get("doi"))
    assert {k: v for k, v in d.items() if len(v) > 1} == {}


# une enveloppe est à la fois en avant et en arrière de son contenu
ENVELOPES = {frozenset(p) for p in [("kidney", "perirenal-fat"), ("rectus-abdominis", "rectus-sheath")]}


def test_no_opposite_relations():
    """A en avant de B et A en arrière de B, pour le même sexe et le même côté, est une contradiction."""
    opp = dict(anterior="posterior", superior="inferior", medial="lateral"); bad = []
    for a, s in STR.items():
        for d, e in opp.items():
            for x in s["relations"][d]:
                for y in s["relations"][e]:
                    if x["target"] == y["target"] and all(x.get(k, y.get(k)) == y.get(k, x.get(k)) for k in ("sex", "side")):
                        bad.append((a, d, e, x["target"]))
                if d != "medial":  # réciproque entre deux fiches
                    for y in STR[x["target"]]["relations"][d]:
                        if y["target"] == a and all(x.get(k, y.get(k)) == y.get(k, x.get(k)) for k in ("sex", "side")):
                            bad.append((a, d, "réciproque", x["target"]))
    assert [b for b in bad if frozenset((b[0], b[3])) not in ENVELOPES] == []


def test_forbidden_meshes():
    """Rein de Z-Anatomy (licence CC BY-NC) et artères rénales de HuBMAP homme (noms inversés)."""
    for sid, s in STR.items():
        for m in s["meshes"]:
            for o in sum(m["objects"].values(), []):
                assert not (m["source"] == "zanatomy" and o.lower().startswith("kidney")), sid
                assert not (m["source"] == "hubmap_m" and "renal_artery" in o.lower()), sid
            assert (m["model"] == "female") == (m["source"] == "hubmap_f"), sid


def test_failures_are_all_listed():
    """Tout échec géométrique figure dans la liste des anomalies, et aucune anomalie réparée n'y reste."""
    known = json.loads((ROOT / "data/known_issues.json").read_text())
    assert {key(r) for r in CHECKS if r["result"] == "échec"} == set(known)


def test_mandatory_relations_all_reported():
    ids = {r["id"] for r in json.loads((ROOT / "data/mandatory_relations.json").read_text())}
    done = {r["id"] for r in CHECKS if r["family"] == "Rapport obligatoire"}
    assert ids == done and all(r["refs"] for r in CHECKS if r["family"] in ("Rapport obligatoire", "Rapport de fiche"))


@pytest.mark.parametrize("model", ["male", "female"])
def test_model_is_not_mirrored(model):
    """Organes asymétriques : un modèle en miroir échoue ici, même si ses noms droite/gauche sont cohérents."""
    x = {e["id"]: (e["lo"][0] + e["hi"][0]) / 2 for e in json.loads((ROOT / "reports/extents.json").read_text()) if e["model"] == model and e["source"] in ("bp3d", "hubmap_f")}
    assert x["liver"] < 0 < x["spleen"]
    assert x["inferior-vena-cava"] < x["abdominal-aorta"]
    assert x["ascending-colon"] < x["descending-colon"] and x["gallbladder"] < 0


def test_reports_are_up_to_date():
    """Les résultats correspondent aux fiches et au code actuels (sinon relancer run_checks.py)."""
    assert (ROOT / "reports/fingerprint.txt").read_text().strip() == fingerprint()


@pytest.mark.parametrize("source,right,left", [("zanatomy", ["Liver", "Inferior vena cava (abdominal part)"], ["Spleen"]),
                                               ("hubmap_m", ["SBU_M_Intestine_Large/VH_M_caecum"], ["VH_M_Blood_Vasculature_Spleen"])])
def test_other_sources_are_not_mirrored(source, right, left):
    if not (CACHE / f"{source}.npz").exists():
        pytest.skip("cache de maillages absent")
    x = lambda q: [mesh(source, n)[0][:, 0].mean() for n in names(source) if n.startswith(q)]
    assert all(v < 0 for q in right for v in x(q)) and all(v > 0 for q in left for v in x(q)) and x(left[0]) and x(right[0])
