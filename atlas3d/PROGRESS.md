# PROGRESS.md

## État
- Étape 0 : livrée, **en attente de validation**. Étape 1 non commencée. Aucun code écrit.
- Rapport : `docs/etape-0.md`

## Pour reprendre
1. Lire `AGENTS.md`, puis `docs/etape-0.md`.
2. Récupérer l'atlas auprès de l'utilisateur (hors Git). SHA-256 attendu : `569c10b75d7acd6317eb9ccfef33ab6dee4f9fe53c8e18655664f768d3cb6686` (605 pages).
3. Re-télécharger les sources 3D aux versions figées dans `docs/etape-0.md`, section 2.
4. Attendre les réponses aux questions de la section 6 avant de commencer l'étape 1.

## Journal des décisions
| N° | Décision | Statut |
|---|---|---|
| D1 | Atlas de référence : Netter, 5e édition française, 2011 | Choisi par l'utilisateur |
| D2 | Base masculine : BodyParts3D 4.0, complétée par Z-Anatomy | Proposé |
| D3 | Base féminine : HuBMAP, modèle Visible Human Female | Proposé |
| D4 | Modèle masculin HuBMAP exclu comme base (noms des artères rénales inversés, artères iliaques, gonadiques et muscles absents) ; pièces isolées à tester une par une | Proposé |
| D5 | Atlas SPL exclu comme base (hauteurs non physiologiques) | Proposé |
| D6 | Le PDF n'entre jamais dans Git (droits d'auteur, dépôt public) | Appliqué |
| D7 | Style original inspiré de l'atlas ; structures manquantes modélisées d'après les planches (niveau C) ; organes issus de l'imagerie | Style demandé par l'utilisateur ; répartition proposée |

## Contrôle indépendant
Premier passage : bloqué, 11 écarts, corrigés. Pas de second passage. À recontrôler en étape 1 : BodyParts3D (test direct), licence de Z-Anatomy.
