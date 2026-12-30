# Atlas 3D abdomen et pelvis

Base anatomique structurée et contrôles géométriques (étape 1). Règles : `AGENTS.md`. État : `PROGRESS.md`.

**Usage pédagogique. Ne remplace pas l'imagerie du patient.**

| Dossier | Contenu |
|---|---|
| `data/registry.json` | Liste des structures (identifiant, nom, côté, sexe) |
| `data/structures/` | Une fiche par structure, chaque fait avec sa référence |
| `data/mandatory_relations.json` | Rapports obligatoires demandés par le chirurgien |
| `data/dimension_checks.json` | Dimensions publiées comparées aux maillages |
| `data/sources.json` | Sources 3D, versions, empreintes, licences |
| `schemas/` | Schéma JSON des fiches |
| `geometry/` | Import, mesures, contrôles |
| `reports/` | Résultats des contrôles |

## Reproduire
Les maillages restent hors Git. Python 3.13.

```sh
pip install -r requirements.txt
export ATLAS_CACHE=/chemin/cache
python geometry/import_bp3d.py DOSSIER_BP3D        # partof.zip, isa.zip et les deux listes *_element_parts.txt
python geometry/import_blender.py zanatomy Startup.blend
python geometry/import_blender.py hubmap_f DOSSIER_VH_Female
python geometry/import_blender.py hubmap_m DOSSIER_VH_Male
python geometry/validate_data.py                   # fiches
python geometry/run_checks.py                      # géométrie, écrit reports/
pytest
```

## Lire un résultat
- **conforme** : au moins 90 % des mailles de projection vont dans le bon sens.
- **échec** : 50 % ou moins.
- **non concluant** : entre les deux, ou recouvrement trop faible pour mesurer.
- **non testable** : structure absente du modèle.
- **ordre conforme, pénétration** : bon sens, mais les deux maillages se traversent de plus de 1 mm.

Un contrôle non concluant n'est jamais compté comme réussi.

`pytest` réussit quand chaque échec géométrique est **listé** dans `data/known_issues.json`. Un succès de `pytest` ne veut donc pas dire que la géométrie est juste : lire `reports/checks.md`.
