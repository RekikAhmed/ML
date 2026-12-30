# AGENTS.md : règles du projet atlas 3D abdomen et pelvis

À lire en entier avant toute action. Lire ensuite `PROGRESS.md`.

## Règles absolues
1. Ne jamais inventer une géométrie, un rapport, une mesure, une variante ou une référence. Si l'information manque : écrire « non documenté » et l'ajouter à la liste des lacunes.
2. Ne pas fabriquer les organes avec des formes primitives ni à partir des images 2D du PDF. La géométrie vient de modèles 3D issus d'imagerie ou de coupes anatomiques réelles.
3. Une structure absente des sources 3D (petit vaisseau, nerf, fascia) peut être modélisée à la main si son trajet est décrit par une source citée. Elle porte l'étiquette « schématique » et un rendu visuel distinct.
4. Chaque structure a une fiche de traçabilité : source du maillage, licence, page de l'atlas, autres références, niveau de confiance.
   - A : géométrie issue d'imagerie, rapports confirmés par l'atlas
   - B : géométrie adaptée, rapports confirmés
   - C : schématique, trajet décrit par une source
5. Si l'atlas et une autre source se contredisent, montrer les deux versions à l'utilisateur. Ne pas trancher seul.
6. Le PDF sert pour les faits (noms, rapports, trajets). Ne recopier ni ses planches ni ses textes dans l'application.
7. Ne jamais annoncer « terminé » ou « vérifié » sans montrer le test et son résultat.

## Règles de travail
- S'arrêter à la fin de chaque étape et attendre la validation de l'utilisateur.
- Ne jamais déposer dans Git : le PDF de l'atlas, un extrait ou une planche de celui-ci, ni aucune donnée patient.
- Citer l'atlas par numéro de planche et numéro de page PDF.
- Un maillage source n'est jamais présumé juste : il passe les tests de rapports et de latéralité avant d'entrer dans la base.
- Toute référence bibliographique porte un PMID ou un DOI vérifié.
- Le vérificateur indépendant contrôle, ne corrige pas, et peut bloquer une étape.
- Mettre à jour `PROGRESS.md` à chaque session.

## Conventions
- Repère : +X = gauche du patient, +Y = postérieur, +Z = crânial. Unité : mm.
- Interface et documentation en français ; identifiants techniques en anglais.
