"""Écrit docs/lacunes-contradictions.md à partir des fiches."""
import collections
from common import ROOT
from validate_data import SECTIONS, registry, structures

R, S = registry(), structures()
u = collections.Counter(k for s in S.values() for k in s["undocumented"]); na = collections.Counter(k for s in S.values() for k in s["notApplicable"])
L = ["# Lacunes et contradictions", "", "Fichier généré par `geometry/gaps.py`.", "", f"## Sections non documentées, sur {len(S)} fiches",
     "« Non documenté » : aucune source trouvée à ce jour. Rien n'a été inventé.", "", "| Section | Non documenté | Sans objet |", "|---|---|---|"]
L += [f"| {k} | {u[k]} | {na[k]} |" for k in SECTIONS + ["ta2"]] + ["", "## Structures sans maillage", ""]
for m, n in (("male", "Homme"), ("female", "Femme")):
    A = [i for i in S if R[i]["sex"] in ("both", m)]; B = [R[i]["nameFr"] for i in A if not any(x["model"] == m for x in S[i]["meshes"])]
    L.append(f"- **{n}** ({len(B)} sur {len(A)}) : {', '.join(sorted(B))}.")
L += ["", "## Notes et contradictions, par fiche", "Aucune contradiction n'est tranchée.", ""]
L += [f"- **{R[i]['nameFr']}** : {' '.join(s['notes'])}" for i, s in sorted(S.items(), key=lambda t: R[t[0]]["nameFr"]) if s.get("notes")]
(ROOT / "docs/lacunes-contradictions.md").write_text("\n".join(L) + "\n")
