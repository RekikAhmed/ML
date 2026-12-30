# Étape 1 : base anatomique et tests de rapports

Aucune interface n'est construite. **La géométrie brute n'est pas encore utilisable au bloc** : voir les échecs.

## Livré
- 248 fiches (`data/structures/`), 1396 faits, 974 rapports, 297 variantes, 246 dimensions. Chaque fait porte une planche et une page, ou un PMID.
- 369 articles cités : 368 lus en résumé seulement, 1 en entier. 38 n'ont pas de DOI dans PubMed.
- Import, moteur de mesure, contrôles et rapport reproductibles.
- Détail : `reports/checks.md` (mesures), `docs/lacunes-contradictions.md` (lacunes, contradictions).

## Constats qui changent la suite
1. **Z-Anatomy ne se superpose pas à BodyParts3D.** Après recalage global : 2 à 5 mm d'erreur médiane sur l'os, 4 à 11 mm sur les organes et les vaisseaux. Aucun rapport n'est donc mesuré entre les deux. 308 rapports et liaisons restent « non testables » pour cette raison.
2. **BodyParts3D contient des pénétrations** : reins dans le psoas (11 et 12,5 mm), uretères dans le psoas (7 et 8 mm), surrénale gauche dans la rate (11 mm).
3. **Hile masculin** : la veine rénale passe derrière l'artère des deux côtés, à l'inverse de l'ordre classique retenu.
4. **Femme** : reins plus grands que les plages publiées (179 et 251 cm³), côlon ascendant dans le rein droit (10,5 mm), uretère droit qui ne croise pas l'artère utérine.
5. **Homme** : testicules (6,8 et 6,7 cm³) et prostate (11,6 cm³) sous les valeurs publiées.

## Contrôle indépendant
Premier passage : bloqué, 13 écarts dont 3 bloquants (coque du rein féminin comptée comme vide, pénétrations masquées, rate placée en avant de la surrénale gauche). Second passage : **validé**, 8 écarts mineurs. Ces 8 corrections ont été faites ensuite et n'ont pas été revues par le vérificateur.

Il a comparé 40 fiches sur 248 aux planches, vérifié l'existence et le DOI des 369 articles, et relu plus de 60 résumés. **208 fiches n'ont pas été relues par un second œil.**

## Limites des tests
- `pytest` réussit quand chaque échec est listé ; cela ne prouve pas que la géométrie est juste.
- Dans 26 paires d'organes féminins, les deux maillages sont ouverts : pénétration non mesurable.
- Le test de latéralité vérifie les coordonnées et des organes asymétriques, pas la réalité d'un patient.
