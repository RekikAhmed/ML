"""reports/checks.json -> reports/checks.md, et contrôle de la liste des anomalies connues.

Usage : python geometry/report.py            écrit le rapport
        python geometry/report.py --accept   réécrit aussi data/known_issues.json (après examen humain)
"""
import collections, json, sys
from common import ROOT

ORDER = ["Rapport obligatoire", "Continuité vasculaire", "Dimension", "Interpénétration", "Rapport de fiche", "Latéralité", "Maillage fermé"]
ACTION = {
    "Maillage fermé": "Réparer avant export (étapes 2 à 4)",
    "Interpénétration": "Corriger les maillages et mesurer le déplacement (étape de la région)",
    "Continuité vasculaire": "Raccorder ou modéliser le segment manquant en « schématique »",
    "Rapport de fiche": "Vérifier la planche et le maillage, puis corriger ou exclure",
    "Dimension": "Ne pas utiliser ce maillage sans correction d'échelle sourcée",
    "Rapport obligatoire": "Bloquant pour l'affichage de cette structure",
}
SPECIAL = {
    "M4a": "Ordre classique affiché avec avertissement (D9) ; géométrie à adapter à l'étape 2",
    "female|kidney.length.L": "Maillage plein et cohérent, mais rein gauche plus grand que les plages publiées : à signaler, sans changer l'échelle",
    "female|kidney.volume.R": "Rein plus grand que la plage publiée : à signaler, sans changer l'échelle",
    "female|kidney.volume.L": "Rein plus grand que la plage publiée : à signaler, sans changer l'échelle",
    "M6": "Trajet à corriger à l'étape 3 ; ne pas afficher ce croisement comme fiable",
}


def key(r):
    return f"{r['family']}|{r['model']}|{r['id']}|{r.get('side')}"


def ref(r):
    out = [f"pl. {x['plate']} (p. {x['page']})" if x["type"] == "atlas" else f"PMID {x['pmid']}" for x in r["refs"]]
    return ", ".join(dict.fromkeys(out)) or "—"


def action(r):
    return SPECIAL.get(r["id"]) or SPECIAL.get(f"{r['model']}|{r['id']}", ACTION.get(r["family"], ""))


def main():
    R = json.loads((ROOT / "reports/checks.json").read_text())
    c = collections.Counter((r["family"], r["model"], r["result"]) for r in R)
    cols = ["conforme", "ordre conforme, pénétration", "non concluant", "non testable", "échec"]; sex = dict(male="homme", female="femme")
    L = ["# Contrôles géométriques", "", "Fichier généré par `geometry/report.py`. Lecture des résultats : voir `README.md`.", "",
         "| Famille | Modèle | " + " | ".join(cols) + " |", "|---|---|" + "---|" * 5]
    for f in ORDER:
        for m in sex:
            if any(c[f, m, k] for k in cols):
                L.append(f"| {f} | {sex[m]} | " + " | ".join(str(c[f, m, k]) for k in cols) + " |")
    row = lambda r: f"| {r['label']} | {sex[r['model']]} | {r['result']} | {r['detail']} | {ref(r)} | {action(r) if r['result'] == 'échec' or 'pénètrent' in r['detail'] else ''} |"
    head = ["| Test | Modèle | Résultat | Mesure | Source | Action |", "|---|---|---|---|---|---|"]
    L += ["", "## Rapports obligatoires", ""] + head + [row(r) for r in R if r["family"] == "Rapport obligatoire"]
    for f in ORDER[1:]:
        X = [r for r in R if r["family"] == f and r["result"] in (("échec",) if f in ("Maillage fermé", "Rapport de fiche") else ("échec", "non concluant"))]
        if X:
            L += ["", f"## {f} : échecs" + ("" if f in ("Maillage fermé", "Rapport de fiche") else " et résultats non concluants"), ""] + head + [row(r) for r in X]
    (ROOT / "reports/checks.md").write_text("\n".join(L) + "\n")
    if "--accept" in sys.argv:
        K = {key(r): action(r) for r in R if r["result"] == "échec"}
        (ROOT / "data/known_issues.json").write_text(json.dumps(K, ensure_ascii=False, indent=0, sort_keys=True))
        print(len(K), "anomalies enregistrées")


if __name__ == "__main__":
    main()
