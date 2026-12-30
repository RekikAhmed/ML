# Contrôles géométriques

Fichier généré par `geometry/report.py`. Lecture des résultats : voir `README.md`.

| Famille | Modèle | conforme | ordre conforme, pénétration | non concluant | non testable | échec |
|---|---|---|---|---|---|---|
| Rapport obligatoire | homme | 7 | 3 | 3 | 2 | 2 |
| Rapport obligatoire | femme | 4 | 0 | 5 | 8 | 2 |
| Continuité vasculaire | homme | 92 | 0 | 10 | 33 | 5 |
| Continuité vasculaire | femme | 46 | 0 | 0 | 0 | 1 |
| Dimension | homme | 12 | 0 | 1 | 1 | 2 |
| Dimension | femme | 7 | 0 | 2 | 2 | 3 |
| Interpénétration | homme | 132 | 0 | 17 | 0 | 11 |
| Interpénétration | femme | 62 | 0 | 3 | 26 | 2 |
| Rapport de fiche | homme | 363 | 0 | 95 | 275 | 15 |
| Rapport de fiche | femme | 169 | 0 | 50 | 0 | 14 |
| Latéralité | homme | 149 | 0 | 0 | 0 | 0 |
| Latéralité | femme | 38 | 0 | 0 | 2 | 0 |
| Maillage fermé | homme | 174 | 0 | 0 | 0 | 53 |
| Maillage fermé | femme | 25 | 0 | 0 | 0 | 71 |

## Rapports obligatoires

| Test | Modèle | Résultat | Mesure | Source | Action |
|---|---|---|---|---|---|
| Artère rénale droite en arrière de la VCI | femme | conforme | centres 8.5 mm, surfaces -0.0 mm, 100 % de 27 mailles ; interpénétration non mesurable (maillages ouverts) | pl. 310 (p. 335) |  |
| Artère rénale droite en arrière de la VCI | homme | ordre conforme, pénétration | centres 10.7 mm, surfaces -0.0 mm, 100 % de 55 mailles ; les maillages se pénètrent de 1.8 mm, à corriger | pl. 310 (p. 335) | Bloquant pour l'affichage de cette structure |
| Veine rénale gauche en avant de l'aorte | femme | conforme | centres 13.2 mm, surfaces 1.2 mm, 100 % de 104 mailles ; interpénétration non mesurable (maillages ouverts) | pl. 310 (p. 335) |  |
| Veine rénale gauche en avant de l'aorte | homme | ordre conforme, pénétration | centres 6.4 mm, surfaces -2.8 mm, 100 % de 55 mailles ; les maillages se pénètrent de 4.0 mm, à corriger | pl. 310 (p. 335) | Bloquant pour l'affichage de cette structure |
| Veine rénale gauche en arrière de l'AMS | femme | conforme | centres 8.1 mm, surfaces 3.1 mm, 100 % de 25 mailles ; interpénétration non mesurable (maillages ouverts) | pl. 310 (p. 335) |  |
| Veine rénale gauche en arrière de l'AMS | homme | ordre conforme, pénétration | centres 4.3 mm, surfaces -2.7 mm, 93 % de 28 mailles ; les maillages se pénètrent de 3.2 mm, à corriger | pl. 310 (p. 335) | Bloquant pour l'affichage de cette structure |
| Veine gonadique gauche vers la veine rénale gauche | femme | non testable | absent du modèle : testicular-vein|ovarian-vein | pl. 310 (p. 335) |  |
| Veine gonadique gauche vers la veine rénale gauche | homme | conforme | distance minimale 0.0 mm | pl. 310 (p. 335) |  |
| Veine gonadique droite vers la VCI | femme | non testable | absent du modèle : testicular-vein|ovarian-vein | pl. 310 (p. 335) |  |
| Veine gonadique droite vers la VCI | homme | conforme | distance minimale 0.2 mm | pl. 310 (p. 335) |  |
| Hile : artère rénale en arrière de la veine (droite) | femme | échec | écart antéro-postérieur médian -2.2 mm au bord du hile | pl. 317 (p. 342), PMID 37602117 | Ordre classique affiché avec avertissement (D9) ; géométrie à adapter à l'étape 2 |
| Hile : artère rénale en arrière de la veine (gauche) | femme | conforme | écart antéro-postérieur médian 8.0 mm au bord du hile | pl. 317 (p. 342), PMID 37602117 |  |
| Hile : artère rénale en arrière de la veine (droite) | homme | échec | écart antéro-postérieur médian -8.3 mm au bord du hile | pl. 317 (p. 342), PMID 37602117 | Ordre classique affiché avec avertissement (D9) ; géométrie à adapter à l'étape 2 |
| Hile : artère rénale en arrière de la veine (gauche) | homme | échec | écart antéro-postérieur médian -15.0 mm au bord du hile | pl. 317 (p. 342), PMID 37602117 | Ordre classique affiché avec avertissement (D9) ; géométrie à adapter à l'étape 2 |
| Hile : pelvis rénal en arrière de l'artère (droite) | femme | non concluant | une des structures n'atteint pas la tranche du hile | pl. 329 (p. 354), PMID 37602117 |  |
| Hile : pelvis rénal en arrière de l'artère (gauche) | femme | non concluant | une des structures n'atteint pas la tranche du hile | pl. 329 (p. 354), PMID 37602117 |  |
| Hile : pelvis rénal en arrière de l'artère (droite) | homme | non testable | sources 3D différentes : recalage global trop imprécis (5 à 11 mm sur les organes, data/registration.json) | pl. 329 (p. 354), PMID 37602117 |  |
| Hile : pelvis rénal en arrière de l'artère (gauche) | homme | non testable | sources 3D différentes : recalage global trop imprécis (5 à 11 mm sur les organes, data/registration.json) | pl. 329 (p. 354), PMID 37602117 |  |
| Uretère en arrière des vaisseaux gonadiques (artère) (droite) | femme | non testable | absent du modèle : testicular-artery|ovarian-artery | pl. 316 (p. 341), pl. 381 (p. 410) |  |
| Uretère en arrière des vaisseaux gonadiques (artère) (gauche) | femme | non testable | absent du modèle : testicular-artery|ovarian-artery | pl. 316 (p. 341), pl. 381 (p. 410) |  |
| Uretère en arrière des vaisseaux gonadiques (artère) (droite) | homme | conforme | centres 20.0 mm, surfaces 16.4 mm, 100 % de 23 mailles | pl. 316 (p. 341), pl. 381 (p. 410) |  |
| Uretère en arrière des vaisseaux gonadiques (artère) (gauche) | homme | conforme | centres 17.6 mm, surfaces 13.2 mm, 100 % de 14 mailles | pl. 316 (p. 341), pl. 381 (p. 410) |  |
| Uretère en arrière des vaisseaux gonadiques (veine) (droite) | femme | non testable | absent du modèle : testicular-vein|ovarian-vein | pl. 316 (p. 341), pl. 381 (p. 410) |  |
| Uretère en arrière des vaisseaux gonadiques (veine) (gauche) | femme | non testable | absent du modèle : testicular-vein|ovarian-vein | pl. 316 (p. 341), pl. 381 (p. 410) |  |
| Uretère en arrière des vaisseaux gonadiques (veine) (droite) | homme | conforme | centres 26.2 mm, surfaces 21.2 mm, 100 % de 24 mailles | pl. 316 (p. 341), pl. 381 (p. 410) |  |
| Uretère en arrière des vaisseaux gonadiques (veine) (gauche) | homme | conforme | centres 26.4 mm, surfaces 22.3 mm, 100 % de 15 mailles | pl. 316 (p. 341), pl. 381 (p. 410) |  |
| Uretère en avant des artères iliaques au croisement (droite) | femme | non testable | absent du modèle : common-iliac-artery+external-iliac-artery | pl. 316 (p. 341) |  |
| Uretère en avant des artères iliaques au croisement (gauche) | femme | non testable | absent du modèle : common-iliac-artery+external-iliac-artery | pl. 316 (p. 341) |  |
| Uretère en avant des artères iliaques au croisement (droite) | homme | non concluant | distance minimale 0.1 mm ; à 25 mm du croisement : centres 5.1 mm, surfaces -1.0 mm, 100 % de 31 mailles | pl. 316 (p. 341) |  |
| Uretère en avant des artères iliaques au croisement (gauche) | homme | conforme | distance minimale 4.1 mm ; à 25 mm du croisement : centres 12.8 mm, surfaces 7.1 mm, 100 % de 36 mailles | pl. 316 (p. 341) |  |
| Uretère en avant des veines iliaques au croisement (droite) | femme | non concluant | distance minimale 0.1 mm ; à 25 mm du croisement : centres 1.4 mm, surfaces -3.0 mm, 61 % de 18 mailles | pl. 316 (p. 341) |  |
| Uretère en avant des veines iliaques au croisement (gauche) | femme | non concluant | distance minimale 3.9 mm ; à 25 mm du croisement : centres 14.0 mm, surfaces 12.2 mm, 100 % de 6 mailles | pl. 316 (p. 341) |  |
| Uretère en avant des veines iliaques au croisement (droite) | homme | non concluant | distance minimale 0.8 mm ; à 25 mm du croisement : centres 6.5 mm, surfaces -1.9 mm, 67 % de 21 mailles | pl. 316 (p. 341) |  |
| Uretère en avant des veines iliaques au croisement (gauche) | homme | non concluant | distance minimale 0.1 mm ; à 25 mm du croisement : centres 10.2 mm, surfaces 1.8 mm, 86 % de 29 mailles | pl. 316 (p. 341) |  |
| Uretère sous l'artère utérine (droite) | femme | échec | distance minimale 7.0 mm ; à 25 mm du croisement : aucun recouvrement en projection | pl. 315 (p. 340), pl. 316 (p. 341) | Trajet à corriger à l'étape 3 ; ne pas afficher ce croisement comme fiable |
| Uretère sous l'artère utérine (gauche) | femme | non concluant | distance minimale 0.6 mm ; à 25 mm du croisement : centres 2.3 mm, surfaces 0.2 mm, 60 % de 5 mailles | pl. 315 (p. 340), pl. 316 (p. 341) |  |

## Continuité vasculaire : échecs et résultats non concluants

| Test | Modèle | Résultat | Mesure | Source | Action |
|---|---|---|---|---|---|
| Artère cystique (M) relié à Artère hépatique propre | femme | échec | distance minimale 10.0 mm | pl. 283 (p. 307), pl. 284 (p. 308) | Raccorder ou modéliser le segment manquant en « schématique » |
| Complexe veineux dorsal (Santorini) (M) relié à Artère dorsale du pénis | homme | non concluant | distance minimale 3.5 mm | pl. 361 (p. 390), pl. 385 (p. 414) |  |
| Artère épigastrique inférieure (L) relié à Artère iliaque externe | homme | non concluant | distance minimale 4.6 mm | pl. 249 (p. 273), pl. 257 (p. 281) |  |
| Veine phrénique inférieure (L) relié à Veine surrénale | homme | échec | distance minimale 16.5 mm | pl. 258 (p. 282), pl. 310 (p. 335) | Raccorder ou modéliser le segment manquant en « schématique » |
| Veine iliaque interne (L) relié à Veine pudendale interne | homme | échec | distance minimale 6.1 mm | pl. 258 (p. 282), pl. 379 (p. 408) | Raccorder ou modéliser le segment manquant en « schématique » |
| Veine iliaque interne (R) relié à Veine pudendale interne | homme | non concluant | distance minimale 2.5 mm | pl. 258 (p. 282), pl. 379 (p. 408) |  |
| Veine iliaque interne (L) relié à Veine obturatrice | homme | échec | distance minimale 11.0 mm | pl. 258 (p. 282), pl. 379 (p. 408) | Raccorder ou modéliser le segment manquant en « schématique » |
| Veine iliaque interne (R) relié à Veine obturatrice | homme | non concluant | distance minimale 3.9 mm | pl. 258 (p. 282), pl. 379 (p. 408) |  |
| Veine pudendale interne (L) relié à Veine iliaque interne | homme | échec | distance minimale 6.1 mm | pl. 258 (p. 282), pl. 379 (p. 408) | Raccorder ou modéliser le segment manquant en « schématique » |
| Veine pudendale interne (R) relié à Veine iliaque interne | homme | non concluant | distance minimale 2.5 mm | pl. 258 (p. 282), pl. 379 (p. 408) |  |
| Veine obturatrice (L) relié à Veine iliaque interne | homme | échec | distance minimale 11.0 mm | pl. 258 (p. 282), pl. 379 (p. 408) | Raccorder ou modéliser le segment manquant en « schématique » |
| Veine obturatrice (R) relié à Veine iliaque interne | homme | non concluant | distance minimale 3.9 mm | pl. 258 (p. 282), pl. 379 (p. 408) |  |
| Veine porte hépatique (M) relié à Veine splénique | homme | non concluant | distance minimale 4.6 mm | pl. 289 (p. 313), pl. 292 (p. 316) |  |
| Branche postérieure de l'artère rénale (L) relié à Artères segmentaires du rein | homme | non concluant | distance minimale 3.4 mm | pl. 312 (p. 337) |  |
| Artères segmentaires du rein (L) relié à Branche postérieure de l'artère rénale | homme | non concluant | distance minimale 3.4 mm | pl. 312 (p. 337) |  |
| Veine splénique (M) relié à Veine porte hépatique | homme | non concluant | distance minimale 4.6 mm | pl. 289 (p. 313), pl. 292 (p. 316) |  |

## Dimension : échecs et résultats non concluants

| Test | Modèle | Résultat | Mesure | Source | Action |
|---|---|---|---|---|---|
| Rein (L) : longueur (moyenne ± 2 écarts-types) | femme | échec | 133.4 mm ; publié 84.3 à 121.1 | PMID 23272438 | Maillage plein et cohérent, mais rein gauche plus grand que les plages publiées : à signaler, sans changer l'échelle |
| Rein (L) : volume (moyenne ± 2 écarts-types) | femme | échec | 251.5 cm3 ; publié 66.5 à 155.8 | PMID 33510517 | Rein plus grand que la plage publiée : à signaler, sans changer l'échelle |
| Rein (R) : volume (moyenne ± 2 écarts-types) | femme | échec | 179.0 cm3 ; publié 66.5 à 153.7 | PMID 33510517 | Rein plus grand que la plage publiée : à signaler, sans changer l'échelle |
| Ovaire (L) : volume (entre moyennes par âge) | femme | non concluant | 1.0 cm3 ; publié 1.8 à 6.6 | PMID 10831351 |  |
| Ovaire (R) : volume (entre moyennes par âge) | femme | non concluant | 1.0 cm3 ; publié 1.8 à 6.6 | PMID 10831351 |  |
| Prostate (M) : volume (entre valeurs centrales publiées) | homme | non concluant | 11.6 cm3 ; publié 27 à 42 | PMID 40256658, PMID 23409401 |  |
| Testicule (L) : volume (limite inférieure publiée) | homme | échec | 6.7 cm3 ; publié 11 au minimum | PMID 33244893 | Ne pas utiliser ce maillage sans correction d'échelle sourcée |
| Testicule (R) : volume (limite inférieure publiée) | homme | échec | 6.8 cm3 ; publié 12 au minimum | PMID 33244893 | Ne pas utiliser ce maillage sans correction d'échelle sourcée |

## Interpénétration : échecs et résultats non concluants

| Test | Modèle | Résultat | Mesure | Source | Action |
|---|---|---|---|---|---|
| Glande surrénale (L) / Rein (L) | homme | échec | profondeur 5.9 mm, 20 % de la surface | — | Corriger les maillages et mesurer le déplacement (étape de la région) |
| Glande surrénale (L) / Rate (M) | homme | échec | profondeur 11.0 mm, 20 % de la surface | — | Corriger les maillages et mesurer le déplacement (étape de la région) |
| Glande surrénale (R) / Rein (R) | homme | non concluant | profondeur 4.1 mm, 22 % de la surface | — |  |
| Glande surrénale (R) / Foie (M) | homme | non concluant | profondeur 2.6 mm, 0 % de la surface ; un seul sens mesuré (un maillage ouvert) | — |  |
| Côlon ascendant (M) / Vésicule biliaire (M) | femme | non concluant | profondeur 3.0 mm, 0 % de la surface ; un seul sens mesuré (un maillage ouvert) | — |  |
| Côlon ascendant (M) / Rein (R) | femme | échec | profondeur 10.5 mm, 9 % de la surface ; un seul sens mesuré (un maillage ouvert) | — | Corriger les maillages et mesurer le déplacement (étape de la région) |
| Côlon ascendant (M) / Muscle grand psoas (R) | homme | échec | profondeur 12.5 mm, 3 % de la surface | — | Corriger les maillages et mesurer le déplacement (étape de la région) |
| Côlon descendant (M) / Muscle grand psoas (L) | homme | échec | profondeur 17.7 mm, 10 % de la surface | — | Corriger les maillages et mesurer le déplacement (étape de la région) |
| Côlon descendant (M) / Rectum (M) | homme | échec | profondeur 11.8 mm, 12 % de la surface | — | Corriger les maillages et mesurer le déplacement (étape de la région) |
| Côlon descendant (M) / Uretère (L) | homme | non concluant | profondeur 3.7 mm, 3 % de la surface | — |  |
| Côlon descendant (M) / Vessie (M) | homme | non concluant | profondeur 3.3 mm, 5 % de la surface | — |  |
| Duodénum (M) / Veine cave inférieure (M) | homme | non concluant | profondeur 2.1 mm, 1 % de la surface | — |  |
| Duodénum (M) / Pancréas (M) | homme | non concluant | profondeur 4.0 mm, 10 % de la surface | — |  |
| Vésicule biliaire (M) / Côlon transverse (M) | femme | non concluant | profondeur 4.5 mm, 1 % de la surface ; un seul sens mesuré (un maillage ouvert) | — |  |
| Veine cave inférieure (M) / Foie (M) | homme | échec | profondeur 10.4 mm, 1 % de la surface ; un seul sens mesuré (un maillage ouvert) | — | Corriger les maillages et mesurer le déplacement (étape de la région) |
| Veine cave inférieure (M) / Pancréas (M) | homme | non concluant | profondeur 4.9 mm, 4 % de la surface | — |  |
| Rein (L) / Pancréas (M) | femme | échec | profondeur 5.0 mm, 4 % de la surface ; un seul sens mesuré (un maillage ouvert) | — | Corriger les maillages et mesurer le déplacement (étape de la région) |
| Rein (L) / Muscle grand psoas (L) | homme | échec | profondeur 10.9 mm, 7 % de la surface | — | Corriger les maillages et mesurer le déplacement (étape de la région) |
| Rein (L) / Rate (M) | homme | non concluant | profondeur 3.3 mm, 2 % de la surface | — |  |
| Rein (R) / Muscle grand psoas (R) | homme | échec | profondeur 12.5 mm, 13 % de la surface | — | Corriger les maillages et mesurer le déplacement (étape de la région) |
| Rein (R) / Côlon transverse (M) | femme | non concluant | profondeur 3.5 mm, 0 % de la surface ; un seul sens mesuré (un maillage ouvert) | — |  |
| Foie (M) / Estomac (M) | homme | échec | profondeur 12.4 mm, 1 % de la surface ; un seul sens mesuré (un maillage ouvert) | — | Corriger les maillages et mesurer le déplacement (étape de la région) |
| Muscle grand psoas (L) / Uretère (L) | homme | échec | profondeur 7.1 mm, 18 % de la surface | — | Corriger les maillages et mesurer le déplacement (étape de la région) |
| Muscle grand psoas (L) / Vertèbre L1 (M) | homme | non concluant | profondeur 3.7 mm, 1 % de la surface | — |  |
| Muscle grand psoas (L) / Vertèbre L3 (M) | homme | non concluant | profondeur 2.9 mm, 0 % de la surface | — |  |
| Muscle grand psoas (L) / Vertèbre L5 (M) | homme | non concluant | profondeur 3.5 mm, 1 % de la surface | — |  |
| Muscle grand psoas (R) / Uretère (R) | homme | échec | profondeur 8.0 mm, 18 % de la surface | — | Corriger les maillages et mesurer le déplacement (étape de la région) |
| Muscle grand psoas (R) / Vertèbre L1 (M) | homme | non concluant | profondeur 4.0 mm, 2 % de la surface | — |  |
| Muscle grand psoas (R) / Vertèbre L2 (M) | homme | non concluant | profondeur 2.4 mm, 2 % de la surface | — |  |
| Muscle grand psoas (R) / Vertèbre L3 (M) | homme | non concluant | profondeur 3.0 mm, 1 % de la surface | — |  |
| Muscle grand psoas (R) / Vertèbre L4 (M) | homme | non concluant | profondeur 2.5 mm, 1 % de la surface | — |  |
| Muscle grand psoas (R) / Vertèbre L5 (M) | homme | non concluant | profondeur 3.9 mm, 1 % de la surface | — |  |
| Rate (M) / Estomac (M) | homme | non concluant | profondeur 2.4 mm, 1 % de la surface | — |  |

## Rapport de fiche : échecs

| Test | Modèle | Résultat | Mesure | Source | Action |
|---|---|---|---|---|---|
| Veine porte hépatique en arrière de Conduit cholédoque | femme | échec | centres -2.2 mm, surfaces -6.2 mm, 4 % de 27 mailles ; à 25 mm du point le plus proche : centres -2.2 mm, surfaces -6.2 mm, 4 % de 27 mailles | pl. 265 (p. 289), pl. 280 (p. 304) | Vérifier la planche et le maillage, puis corriger ou exclure |
| Veine porte hépatique en arrière de Conduit hépatique commun | femme | échec | centres -2.2 mm, surfaces -5.8 mm, 11 % de 9 mailles ; à 25 mm du point le plus proche : centres -2.2 mm, surfaces -5.8 mm, 11 % de 9 mailles | pl. 278 (p. 302), pl. 280 (p. 304), pl. 327 (p. 352) | Vérifier la planche et le maillage, puis corriger ou exclure |
| Aorte abdominale en avant de Diaphragme | homme | échec | centres -7.6 mm, surfaces -17.1 mm, 28 % de 274 mailles ; à 25 mm du point le plus proche : centres -2.1 mm, surfaces -10.1 mm, 32 % de 117 mailles | pl. 173 (p. 190) | Vérifier la planche et le maillage, puis corriger ou exclure |
| Glande surrénale (G) latéral à Artère phrénique inférieure (G) | homme | échec | centres -73.2 mm, surfaces -80.7 mm, 0 % de 16 mailles ; à 25 mm du point le plus proche : aucun recouvrement en projection | pl. 310 (p. 335) | Vérifier la planche et le maillage, puis corriger ou exclure |
| Glande surrénale (G) latéral à Veine phrénique inférieure (G) | homme | échec | centres -77.6 mm, surfaces -82.2 mm, 0 % de 12 mailles ; à 25 mm du point le plus proche : aucun recouvrement en projection | pl. 258 (p. 282), pl. 310 (p. 335) | Vérifier la planche et le maillage, puis corriger ou exclure |
| Ligament inguinal (D) en avant de Nerf cutané latéral de la cuisse (D) | homme | échec | centres -5.1 mm, surfaces -7.7 mm, 0 % de 11 mailles ; à 25 mm du point le plus proche : centres -5.1 mm, surfaces -7.7 mm, 0 % de 11 mailles | pl. 255 (p. 279) | Vérifier la planche et le maillage, puis corriger ou exclure |
| Ligament inguinal (G) en avant de Nerf cutané latéral de la cuisse (G) | homme | échec | centres -4.1 mm, surfaces -7.8 mm, 0 % de 10 mailles ; à 25 mm du point le plus proche : centres -4.1 mm, surfaces -7.8 mm, 0 % de 10 mailles | pl. 255 (p. 279) | Vérifier la planche et le maillage, puis corriger ou exclure |
| Conduit cholédoque en arrière de Pancréas | femme | échec | centres -5.3 mm, surfaces -13.4 mm, 8 % de 50 mailles ; à 25 mm du point le plus proche : centres -4.6 mm, surfaces -12.9 mm, 17 % de 35 mailles | pl. 286 (p. 310) | Vérifier la planche et le maillage, puis corriger ou exclure |
| Veine mésentérique supérieure en arrière de Pancréas | femme | échec | centres -15.8 mm, surfaces -25.9 mm, 4 % de 96 mailles ; à 25 mm du point le plus proche : centres -11.1 mm, surfaces -16.2 mm, 23 % de 92 mailles | pl. 281 (p. 305), pl. 294 (p. 318) | Vérifier la planche et le maillage, puis corriger ou exclure |
| Conduit cholédoque en avant de Veine porte hépatique | femme | échec | centres -2.2 mm, surfaces -6.2 mm, 4 % de 27 mailles ; à 25 mm du point le plus proche : centres -2.2 mm, surfaces -6.2 mm, 4 % de 27 mailles | pl. 283 (p. 307) | Vérifier la planche et le maillage, puis corriger ou exclure |
| Ligament sacro-tubéral (D) en arrière de Nerf pudendal (D) | homme | échec | centres -2.6 mm, surfaces -3.6 mm, 3 % de 30 mailles ; à 25 mm du point le plus proche : centres -2.7 mm, surfaces -3.6 mm, 0 % de 27 mailles | pl. 491 (p. 526) | Vérifier la planche et le maillage, puis corriger ou exclure |
| Ligament sacro-tubéral (G) en arrière de Nerf pudendal (G) | homme | échec | centres -0.8 mm, surfaces -2.0 mm, 36 % de 28 mailles ; à 25 mm du point le plus proche : centres -0.8 mm, surfaces -2.0 mm, 36 % de 28 mailles | pl. 491 (p. 526) | Vérifier la planche et le maillage, puis corriger ou exclure |
| Côlon sigmoïde au-dessus de Rectum | femme | échec | centres -2.0 mm, surfaces -25.5 mm, 41 % de 37 mailles ; à 25 mm du point le plus proche : centres -1.3 mm, surfaces -11.2 mm, 43 % de 23 mailles | pl. 276 (p. 300), pl. 371 (p. 400) | Vérifier la planche et le maillage, puis corriger ou exclure |
| Muscle transverse de l'abdomen (D) latéral à Muscle droit de l'abdomen (D) | homme | échec | centres -17.7 mm, surfaces -43.1 mm, 37 % de 846 mailles ; à 25 mm du point le plus proche : centres 0.9 mm, surfaces -3.4 mm, 84 % de 135 mailles | pl. 245 (p. 269) | Vérifier la planche et le maillage, puis corriger ou exclure |
| Muscle transverse de l'abdomen (G) latéral à Muscle droit de l'abdomen (G) | homme | échec | centres -17.1 mm, surfaces -42.7 mm, 37 % de 846 mailles ; à 25 mm du point le plus proche : centres -0.5 mm, surfaces -25.4 mm, 45 % de 102 mailles | pl. 245 (p. 269) | Vérifier la planche et le maillage, puis corriger ou exclure |
| Veine rénale (D) en avant de Artère rénale (D) | homme | échec | centres -12.2 mm, surfaces -15.4 mm, 32 % de 25 mailles ; à 25 mm du point le plus proche : centres -12.2 mm, surfaces -15.4 mm, 32 % de 25 mailles | pl. 311 (p. 336), pl. 317 (p. 342) | Vérifier la planche et le maillage, puis corriger ou exclure |
| Veine rénale (G) en avant de Artère rénale (G) | homme | échec | centres -13.3 mm, surfaces -21.9 mm, 27 % de 33 mailles ; à 25 mm du point le plus proche : centres -12.4 mm, surfaces -20.3 mm, 26 % de 23 mailles | pl. 311 (p. 336), pl. 317 (p. 342) | Vérifier la planche et le maillage, puis corriger ou exclure |
| Artère rénale (D) en arrière de Veine rénale (D) | homme | échec | centres -12.2 mm, surfaces -15.4 mm, 32 % de 25 mailles ; à 25 mm du point le plus proche : centres -12.2 mm, surfaces -15.4 mm, 32 % de 25 mailles | pl. 311 (p. 336), pl. 317 (p. 342) | Vérifier la planche et le maillage, puis corriger ou exclure |
| Artère rénale (G) en arrière de Veine rénale (G) | homme | échec | centres -13.3 mm, surfaces -21.9 mm, 27 % de 33 mailles ; à 25 mm du point le plus proche : centres -12.4 mm, surfaces -20.2 mm, 26 % de 23 mailles | pl. 311 (p. 336), pl. 317 (p. 342) | Vérifier la planche et le maillage, puis corriger ou exclure |
| Uretère (D) en arrière de Artère colique droite | femme | échec | centres -0.4 mm, surfaces -3.5 mm, 0 % de 10 mailles ; à 25 mm du point le plus proche : centres -0.4 mm, surfaces -3.5 mm, 0 % de 10 mailles | pl. 315 (p. 340) | Vérifier la planche et le maillage, puis corriger ou exclure |
| Utérus en avant de Côlon sigmoïde | femme | échec | centres -20.7 mm, surfaces -41.1 mm, 9 % de 136 mailles ; à 25 mm du point le plus proche : centres -14.6 mm, surfaces -26.9 mm, 20 % de 136 mailles | pl. 344 (p. 373) | Vérifier la planche et le maillage, puis corriger ou exclure |
| Rectum au-dessous de Côlon sigmoïde | femme | échec | centres -2.0 mm, surfaces -25.5 mm, 41 % de 37 mailles ; à 25 mm du point le plus proche : centres -1.5 mm, surfaces -11.6 mm, 41 % de 22 mailles | pl. 276 (p. 300) | Vérifier la planche et le maillage, puis corriger ou exclure |
| Muscle droit de l'abdomen (D) médial à Muscle transverse de l'abdomen (D) | homme | échec | centres -17.7 mm, surfaces -43.1 mm, 37 % de 846 mailles ; à 25 mm du point le plus proche : centres 0.9 mm, surfaces -3.4 mm, 84 % de 135 mailles | pl. 245 (p. 269) | Vérifier la planche et le maillage, puis corriger ou exclure |
| Muscle droit de l'abdomen (G) médial à Muscle transverse de l'abdomen (G) | homme | échec | centres -17.1 mm, surfaces -42.7 mm, 37 % de 846 mailles ; à 25 mm du point le plus proche : centres -0.5 mm, surfaces -25.4 mm, 44 % de 102 mailles | pl. 245 (p. 269) | Vérifier la planche et le maillage, puis corriger ou exclure |
| Artère colique droite en avant de Uretère (D) | femme | échec | centres -0.4 mm, surfaces -3.5 mm, 0 % de 10 mailles ; à 25 mm du point le plus proche : centres -0.4 mm, surfaces -3.5 mm, 0 % de 10 mailles | pl. 315 (p. 340) | Vérifier la planche et le maillage, puis corriger ou exclure |
| Artère utérine (D) au-dessus de Uretère (D) | femme | échec | centres -111.6 mm, surfaces -115.4 mm, 0 % de 9 mailles ; à 25 mm du point le plus proche : aucun recouvrement en projection | pl. 315 (p. 340), pl. 352 (p. 381) | Vérifier la planche et le maillage, puis corriger ou exclure |
| Artère utérine (G) au-dessus de Uretère (G) | femme | échec | centres -40.6 mm, surfaces -44.0 mm, 36 % de 53 mailles ; à 25 mm du point le plus proche : centres 2.3 mm, surfaces 0.2 mm, 60 % de 5 mailles | pl. 315 (p. 340), pl. 352 (p. 381) | Vérifier la planche et le maillage, puis corriger ou exclure |
| Uretère (D) au-dessous de Artère utérine (D) | femme | échec | centres -111.6 mm, surfaces -115.4 mm, 0 % de 9 mailles ; à 25 mm du point le plus proche : aucun recouvrement en projection | pl. 344 (p. 373), pl. 352 (p. 381), pl. 380 (p. 409) | Vérifier la planche et le maillage, puis corriger ou exclure |
| Uretère (G) au-dessous de Artère utérine (G) | femme | échec | centres -40.6 mm, surfaces -44.0 mm, 36 % de 53 mailles ; à 25 mm du point le plus proche : centres 2.3 mm, surfaces 0.2 mm, 60 % de 5 mailles | pl. 344 (p. 373), pl. 352 (p. 381), pl. 380 (p. 409) | Vérifier la planche et le maillage, puis corriger ou exclure |

## Maillage fermé : échecs

| Test | Modèle | Résultat | Mesure | Source | Action |
|---|---|---|---|---|---|
| Aorte abdominale (M) | femme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Appendice vermiforme (M) | femme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Côlon ascendant (M) | femme | échec | 0/2 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Veine lombaire ascendante (L) | homme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Veine lombaire ascendante (R) | homme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Trigone vésical (M) | femme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Caecum (M) | femme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Tronc cœliaque (M) | femme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Conduit cholédoque (M) | femme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Artère hépatique commune (M) | femme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Conduit hépatique commun (M) | femme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Veine iliaque commune (L) | femme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Veine iliaque commune (R) | femme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Artère cystique (M) | femme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Conduit cystique (M) | femme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Côlon descendant (M) | femme | échec | 0/2 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Diaphragme (M) | homme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Conduit déférent (L) | homme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Conduit déférent (R) | homme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Duodénum (M) | femme | échec | 0/4 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Conduit éjaculateur (L) | homme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Conduit éjaculateur (R) | homme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Nerf fémoral (L) | homme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Nerf fémoral (R) | homme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Nerf génito-fémoral (L) | homme | échec | 0/3 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Nerf génito-fémoral (R) | homme | échec | 0/3 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Veines hépatiques (M) | femme | échec | 0/3 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Os coxal (L) | femme | échec | 3/6 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Os coxal (R) | femme | échec | 3/6 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Artère iléo-colique (M) | femme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Iléum (M) | femme | échec | 0/2 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Nerf ilio-hypogastrique (L) | homme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Nerf ilio-hypogastrique (R) | homme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Nerf ilio-inguinal (L) | homme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Nerf ilio-inguinal (R) | homme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Artère ilio-lombaire (L) | homme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Artère ilio-lombaire (R) | homme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Artère glutéale inférieure (L) | homme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Artère glutéale inférieure (R) | homme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Artère mésentérique inférieure (M) | femme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Veine mésentérique inférieure (M) | femme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Veine cave inférieure (M) | femme | échec | 0/2 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Veine iliaque interne (L) | femme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Veine iliaque interne (R) | femme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Muscle oblique interne (L) | homme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Muscle oblique interne (R) | homme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Artère pudendale interne (L) | homme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Artère pudendale interne (R) | homme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Veine pudendale interne (L) | femme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Veine pudendale interne (R) | femme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Jéjunum (M) | femme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Nerf cutané latéral de la cuisse (L) | homme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Nerf cutané latéral de la cuisse (R) | homme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Artère colique gauche (M) | femme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Segments hépatiques (Couinaud) (M) | femme | échec | 0/9 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Segments hépatiques (Couinaud) (M) | homme | échec | 7/8 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Foie (M) | femme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Foie (M) | homme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Artères lombaires (L) | homme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Artères lombaires (R) | homme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Veines lombaires (L) | homme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Veines lombaires (R) | homme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Calices rénaux majeurs (L) | femme | échec | 0/4 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Calices rénaux majeurs (L) | homme | échec | 0/3 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Calices rénaux majeurs (R) | femme | échec | 0/3 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Calices rénaux majeurs (R) | homme | échec | 0/2 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Artère sacrale médiane (M) | homme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Artère colique moyenne (M) | femme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Calices rénaux mineurs (L) | femme | échec | 0/10 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Calices rénaux mineurs (L) | homme | échec | 0/9 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Calices rénaux mineurs (R) | femme | échec | 0/10 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Calices rénaux mineurs (R) | homme | échec | 0/9 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Artère obturatrice (L) | homme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Artère obturatrice (R) | homme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Nerf obturateur (L) | homme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Nerf obturateur (R) | homme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Ligament propre de l'ovaire (L) | femme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Ligament propre de l'ovaire (R) | femme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Pancréas (M) | femme | échec | 0/5 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Conduit pancréatique principal (M) | femme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Veine porte hépatique (M) | femme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Artère hépatique propre (M) | femme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Zone centrale de la prostate (M) | homme | échec | 0/2 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Nerf pudendal (L) | homme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Nerf pudendal (R) | homme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Rectum (M) | femme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Artère rénale (L) | femme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Artère rénale (R) | femme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Hile rénal (L) | femme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Hile rénal (R) | femme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Pelvis rénal (L) | femme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Pelvis rénal (L) | homme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Pelvis rénal (R) | femme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Pelvis rénal (R) | homme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Veine rénale (L) | femme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Veine rénale (R) | femme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Artère colique droite (M) | femme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Sacrum (M) | homme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Nerf sciatique (L) | homme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Nerf sciatique (R) | homme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Artères sigmoïdiennes (M) | femme | échec | 0/3 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Côlon sigmoïde (M) | femme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Rate (M) | femme | échec | 0/5 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Artère splénique (M) | femme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Veine splénique (M) | femme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Artère glutéale supérieure (L) | homme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Artère glutéale supérieure (R) | homme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Artère mésentérique supérieure (M) | femme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Artère mésentérique supérieure (M) | homme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Veine mésentérique supérieure (M) | femme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Artère rectale supérieure (M) | femme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Veine rectale supérieure (M) | femme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Fascia thoraco-lombaire (M) | homme | échec | 0/6 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Fascia transversalis (M) | homme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Côlon transverse (M) | femme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Vessie (M) | femme | échec | 0/4 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Artère utérine (L) | femme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Artère utérine (R) | femme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Col de l'utérus (M) | femme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Trompe utérine (L) | femme | échec | 0/4 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Trompe utérine (R) | femme | échec | 0/4 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Utérus (M) | femme | échec | 0/4 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Vagin (M) | femme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
| Cul-de-sac vésico-utérin (M) | femme | échec | 0/1 objets fermés | — | Réparer avant export (étapes 2 à 4) |
