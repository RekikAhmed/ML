# PROGRESS.md

## État
- Étape 0 : validée par l'utilisateur le 2026-12-30 (choix recommandés acceptés).
- Étape 1 : livrée, **en attente de validation**. Rapport : `docs/etape-1.md`.
- Étape 2 : non commencée. Aucun code d'interface.

## Pour reprendre
1. Lire `AGENTS.md`, puis `docs/etape-1.md`, puis `docs/etape-0.md`.
2. Reconstruire le cache des maillages (`README.md`), puis lancer `run_checks.py`, `report.py`, `pytest`.
3. Récupérer l'atlas auprès de l'utilisateur (hors Git). SHA-256 attendu : `569c10b75d7acd6317eb9ccfef33ab6dee4f9fe53c8e18655664f768d3cb6686` (605 pages).
4. Re-télécharger les sources 3D aux versions figées dans `docs/etape-0.md`, section 2.
5. Attendre la validation de l'étape 1 avant de commencer l'étape 2.

## Journal des décisions
| N° | Décision | Statut |
|---|---|---|
| D1 | Atlas de référence : Netter, 5e édition française, 2011 | Choisi par l'utilisateur |
| D2 | Base masculine : BodyParts3D 4.0, complétée par Z-Anatomy | Accepté le 2026-12-30 |
| D3 | Base féminine : HuBMAP, modèle Visible Human Female | Accepté le 2026-12-30 |
| D4 | Modèle masculin HuBMAP exclu comme base (noms des artères rénales inversés, artères iliaques, gonadiques et muscles absents) ; pièces isolées à tester une par une | Accepté le 2026-12-30 |
| D5 | Atlas SPL exclu comme base (hauteurs non physiologiques) | Accepté le 2026-12-30 |
| D6 | Le PDF n'entre jamais dans Git (droits d'auteur, dépôt public) | Appliqué |
| D7 | Style original inspiré de l'atlas ; structures manquantes modélisées d'après les planches (niveau C) ; organes issus de l'imagerie | Style demandé par l'utilisateur ; répartition acceptée le 2026-12-30 |
| D8 | Aucun rapport n'est mesuré entre deux sources 3D : le recalage global de Z-Anatomy sur BodyParts3D laisse 5 à 11 mm d'erreur sur les organes. Recalage local à mesurer aux étapes 2 à 4 | Appliqué |
| D9 | Hile rénal : ordre classique affiché avec avertissement | Accepté le 2026-12-30 |
| D10 | Base masculine de niveau B ; pas de segmentation de scanner à ce stade | Accepté le 2026-12-30 |
| D11 | Dépôt privé dédié | Accepté ; à créer par l'utilisateur |
| D12 | Artère vésicale inférieure ouverte aux deux sexes dans le registre (planches 316, 380, 382) | Appliqué, à confirmer |

## Contrôle indépendant
- Étape 0 : premier passage bloqué, 11 écarts corrigés. BodyParts3D recontrôlé en étape 1.
- Étape 1 : premier passage bloqué (13 écarts), second passage **validé** ; 8 écarts mineurs corrigés ensuite, non revus.

## À faire en étape 2
- Recaler localement sur BodyParts3D les pièces Z-Anatomy et HuBMAP homme du rétropéritoine, erreur en mm.
- Corriger rein/psoas, uretère/psoas, surrénale/rate, surrénale/rein, veine rénale gauche/aorte/AMS, ordre du hile.
- Relire les fiches du périmètre de l'étape 2 non encore contrôlées.
