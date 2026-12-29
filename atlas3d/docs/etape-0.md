# Étape 0 : lecture de l'atlas, sources, lacunes, choix techniques, plan

Aucun code applicatif n'a été écrit. Les mesures ci-dessous ont été faites sur les fichiers sources bruts, avec des scripts jetables ; elles seront refaites sous forme de tests versionnés à l'étape 1.

## 1. Contrôle du PDF

| Point | Constat |
|---|---|
| Titre | Atlas d'anatomie humaine, 5e édition française, 2011 |
| Auteur | Frank H. Netter, traduction de Pierre Kamina (Elsevier Saunders) |
| Terminologie | Terminologia Anatomica francisée, selon la préface |
| Pages | 605 |
| Abdomen | planches 240 à 330, pages PDF 264 à 355 |
| Pelvis et périnée | planches 331 à 399, pages PDF 360 à 428 |
| Compléments utiles | dos 152 à 173, côtes 180, diaphragme 188 et 189, hanche et plexus lombo-sacral 474 à 491, nerf obturateur 527 |
| Texte | Natif, extractible, accents corrects. Défaut mineur : « œ » mal codé dans certains signets |
| Images | Nettes, 150 ppp ; légendes en texte vectoriel. Suffisant pour lire les rapports |
| Extrait de travail | 168 pages (264 à 431, dont 3 pages finales hors sujet), conservé hors Git |

Limites de l'atlas : il montre peu de variantes, donne très peu de mesures et ne décrit pas les temps opératoires. Il ne suffit donc pas pour les dimensions, les fréquences et les scénarios.

### Incohérence relevée dans l'atlas
Planche 310 (page 335) : la veine phrénique inférieure qui rejoint la veine surrénale gauche, dessinée du côté gauche, est légendée « droite ». La planche 258 (page 282) décrit l'anastomose des veines surrénales **gauches** avec la veine phrénique inférieure. Probable erreur de légende, à confirmer par l'utilisateur.

## 2. Inventaire des sources 3D

| Source | Version examinée | Licence constatée | Contenu utile | Verdict |
|---|---|---|---|---|
| BodyParts3D | 4.0, archive PART-OF, SHA-256 `1fba942…ccee11` | CC BY 4.0 (page officielle, 27/02/2025) | Homme. Maillages réduits de 99 %, seuls distribués. Reins, surrénales et leurs veines, artères rénales segmentaires, gonadiques, iliaques, muscles, os, foie segmenté | **Base masculine proposée** |
| Z-Anatomy | commit `eac6a02`, archive SHA-256 `e029688…9da736` | CC BY-SA 4.0 avant 2027, **CC BY-NC-SA 4.0 à partir de 2027** (voir note). Un modèle de rein cité est CC BY-NC | Homme. 2 964 maillages avec surface (repères compris) et 951 courbes, tout le corps. Dérivé de BodyParts3D ; ajoute nerfs, ganglions, fascias pariétaux, omentums | **Complément masculin proposé** |
| HuBMAP CCF, femme | commit `f1a3a63`, v1.2 et v1.4 | CC BY 4.0 | Utérus, ovaires, trompes, vagin, ligaments, artères utérines, cavités rénales, bassin | **Base féminine proposée** |
| HuBMAP CCF, homme | même commit | CC BY 4.0 | Zones de la prostate, calices, urètre | Exclu comme base : artères rénales mal nommées (section 3) ; ni artères iliaques, ni vaisseaux gonadiques, ni muscles |
| Atlas abdominal SPL (Open Anatomy) | commit `d38bd26` | Licence 3D Slicer, partie B | Scanner et 90 structures environ | Exclu comme base : L1 à L5 mesurent 93 mm de haut, reins 58 et 61 mm. Échelle verticale suspecte |
| Visible Human Project | images brutes | Accès libre depuis 2019, conditions NLM | Coupes : homme 1 mm, femme 0,33 mm | Référence pour contrôler ou segmenter. Accès aux images non testé |
| TotalSegmentator, logiciel | commit `8806051` | Apache 2.0 pour la tâche `total` (117 classes), `liver_segments`, `abdominal_muscles` ; autres tâches sous licence | Segmentation de scanners | Retenu pour l'étape 6 |
| TotalSegmentator, données | 2.0.1 (Zenodo 10047292) | CC BY 4.0 | 1 228 scanners segmentés, 23,6 Go | Contrôle des dimensions. Non téléchargé |

**Note sur la licence de Z-Anatomy.** Le fichier `License.txt` du dépôt renvoie à un [document en ligne](https://docs.google.com/document/d/1peWW_7IiVgTTAwcI_auv38YSJ6qGWRuTMxzzhkRpXIk/edit), lu le 29/12/2026. Il indique « CC-BY-SA 4.0 (Before 2027) or CC-BY-NC-SA 4.0 license (From 2027) » et cite « Kidney – Lissie Cowley – CC-BY-NC 4.0 ». Le vérificateur n'a pas pu ouvrir ce document : lecture non recoupée. Précaution : utiliser la version figée ci-dessus et prendre le rein de BodyParts3D.

### Point critique : aucune source ne donne d'emblée le niveau A
BodyParts3D part d'une IRM à 2 mm d'un volontaire, mais ses détails ont été complétés et ses contours précisés par des illustrateurs à partir de livres et d'atlas ([DOI 10.1093/nar/gkn613](https://doi.org/10.1093/nar/gkn613), PMID 18835852). Selon votre définition, ses structures partent donc du niveau **B**. Le niveau A demanderait une segmentation directe de scanner ou de coupes.

## 3. Vos tests obligatoires, appliqués aux modèles bruts

**BodyParts3D, contrôlé séparément.** Artère rénale droite en arrière de la VCI : conforme, 12,2 mm. Uretère en arrière des vaisseaux gonadiques : conforme, 20 à 27 mm. Reins, surrénales et foie du bon côté. Maillages fermés : 79 sur 80 pour 16 structures demandées. Les veines rénales manquent dans l'archive testée (PART-OF) : elles sont à chercher dans l'archive IS-A, non téléchargée. Test uretère et vaisseaux iliaques : non concluant, car ces maillages regroupent aussi les branches distales.

Écart antéro-postérieur médian en mm, mesuré là où les deux structures se superposent de face. Il s'agit d'un contrôle préliminaire, pas d'une validation.

| Test | Atlas (planche / page) | Z-Anatomy (homme) | HuBMAP homme | HuBMAP femme | Action |
|---|---|---|---|---|---|
| Artère rénale droite en arrière de la VCI | 310 / 335 | Conforme : 14,5 | **ÉCHEC : noms droite/gauche inversés** | Conforme : 8,2 | Ne pas l'utiliser comme base |
| Veine rénale gauche entre aorte et AMS | 310 / 335 | Conforme : 7,0 devant l'aorte, 13,1 derrière l'AMS | Conforme : 9,2 et 26,7 | Conforme : 13,0 et 7,8 | Contrôler les contacts |
| Veine gonadique gauche vers la veine rénale gauche | 310 / 335 | Contact probable : 0,7 | Absente | Absente | Lacune chez la femme |
| Veine gonadique droite vers la VCI | 310 / 335 | Contact probable : 0,8 | Absente | Absente | Lacune chez la femme |
| Hile : veine, artère, pelvis rénal d'avant en arrière | 317 / 342 | Non concluant : au bord du hile, veine en arrière de l'artère de 3 mm à droite, même plan à gauche | Non testable | Non concluant ; seule l'artère en avant du bassinet est établie | Voir contradiction 1 |
| Uretère en arrière des vaisseaux gonadiques | 316 / 341 | Conforme : 16 à 26, mais écart large | Absents | Absents | Vérifier l'écart |
| Uretère en avant des vaisseaux iliaques | 316 / 341 | Non concluant : 1,8 à 2,9 en avant des artères, mais surfaces en contact ; veines non évaluées | Artères iliaques absentes | Artères iliaques absentes | Test au point exact de croisement |
| Uretère sous l'artère utérine | 315 et 316 / 340 et 341 | Sans objet | Sans objet | **Échec probable à droite** : aucun croisement (6,7 mm au plus près). À gauche : contact, position « sous » non établie | Trajet à corriger |

**Détail de l'échec.** Dans HuBMAP homme, v1.2 et v1.4, l'artère nommée « rénale droite » occupe x = +20 à +56 mm, donc le côté gauche, et la « gauche » x = −51 à +4 mm. Le vérificateur a suivi les tracés : l'artère nommée « gauche » passe derrière la VCI et atteint le rein droit ; l'artère nommée « droite » atteint le rein gauche. L'explication la plus probable est un échange des deux noms. Une application qui afficherait ces noms tels quels tromperait sur le côté.

**Latéralité.** Rein droit à droite, foie à droite, rate à gauche, VCI à droite de l'aorte : conforme dans Z-Anatomy.
**Maillages fermés.** HuBMAP : 37 sur 398 (homme) et 30 sur 478 (femme), pour les fichiers examinés. Réparation nécessaire.
**Dimensions.** Reins de Z-Anatomy : 106 mm (gauche) et 104 mm (droit) de haut. Comparaison aux valeurs publiées : étape 1.

## 4. Contradictions à vous soumettre

1. **Ordre au hile rénal.** Votre test demande veine, artère, pelvis. La planche 317 (page 342) montre en coupe la veine en avant de l'artère ; le pelvis rénal n'y est pas légendé. Mais les planches 310 et 316 montrent des branches artérielles au-dessus ou en avant de la veine près du hile. Sur 205 reins étudiés, l'ordre strict n'était présent que dans 9,3 % des cas, contre 19 à 46 % dans les autres séries citées ([DOI 10.7759/cureus.42165](https://doi.org/10.7759/cureus.42165), PMID 37602117). L'écrire comme une règle fixe pourrait tromper lors d'un clampage.
2. **Légende de la planche 310** : voir section 1.

## 5. Lacunes

### Absentes des modèles 3D examinés
| Structure | Homme | Femme | Solution envisagée |
|---|---|---|---|
| Fascia rénal (Gerota, Zuckerkandl), Toldt | Absent | Absent | Schématique, niveau C |
| Fascia endopelvien, Denonvilliers, mésorectum | Absent (arcade tendineuse du muscle élévateur présente) | Absent | Schématique, niveau C |
| Plexus hypogastriques, nerfs hypogastriques, splanchniques pelviens, bandelettes | Absent | Absent | Schématique, niveau C |
| Artères vésicales, ombilicale, rectale moyenne | Absent | Absent | Schématique, niveau C |
| Artères surrénales supérieure et moyenne, veines surrénales | Partiel (BodyParts3D) | Absent | BodyParts3D puis C |
| Zones de la prostate | HuBMAP seulement | Sans objet | Recalage à mesurer, niveau B |
| Calices rénaux séparés | HuBMAP seulement ; probablement fusionnés au bassinet dans Z-Anatomy | Présent | Recalage à mesurer, niveau B |
| Artères iliaques, vaisseaux gonadiques, muscles, nerfs, surrénales | Présent | **Absent** | Adaptation du modèle masculin, niveau B au mieux |
| Veines iliaques externes, urètre, vulve | Sans objet | **Absent** | Adaptation ou schématique |
| Muscles bulbo-spongieux, ischio-caverneux, transverses du périnée | Absent (sphincter anal externe présent) | Absent | Schématique, niveau C |
| Gouttières, culs-de-sac, espaces de Retzius et de Bogros | Absent | Partiel | Espaces définis par leurs parois |

« Absent » signifie : aucun nom correspondant trouvé dans les listes de maillages.

### Absentes du texte des sections utiles de l'atlas
- Zuckerkandl, Toldt, Bogros, mésorectum, Couinaud : aucune occurrence.
- Zones de la prostate : aucune ; la planche 364 utilise l'ancienne division en lobes.
- Artères rénales multiples, veine rénale rétro-aortique : aucune occurrence.
- Abords, positions du patient et temps opératoires : non traités.

Ces points exigent une seconde référence.

### Premières références vérifiées sur PubMed
| Sujet | Donnée | Référence |
|---|---|---|
| Artères rénales accessoires | 21,1 % (111 études) | PMID 39648312, [DOI](https://doi.org/10.1002/ca.24255) |
| Veine rénale rétro-aortique / circum-aortique | 3 % / 3,5 % | PMID 31346244, [DOI](https://doi.org/10.1038/s41598-019-47280-8) |
| Corona mortis | 49,3 % des hémi-bassins (veineuse 41,7 %, artérielle 17,0 %) | PMID 29241998, [DOI](https://doi.org/10.1016/j.injury.2017.12.007) |
| Veine gonadique droite vers la veine rénale droite | 4,41 % | PMID 41111258, [DOI](https://doi.org/10.5115/acb.25.161) |
| Anatomie chirurgicale de la prostate | Revue 2016 à 2025 | PMID 40544124, [DOI](https://doi.org/10.1016/j.eururo.2025.06.002) |

Lecture limitée aux résumés, sauf PMID 37602117 et 18835852 lus en entier. Duplicité urétérale : non documenté à ce jour.

## 6. Questions
1. **Second lien Drive** : il demande une connexion et je n'ai pas pu l'ouvrir. Est-ce un autre ouvrage ?
2. **Usage** : personnel, ou diffusion à des collègues ? Z-Anatomy impose de partager le modèle modifié et le code de l'application en cas de diffusion.
3. **Dépôt** : l'actuel est public et contient un autre projet. Voulez-vous un dépôt privé dédié ?
4. **Géométrie** : validez-vous la section 7, c'est-à-dire planches pour les structures manquantes et imagerie pour les organes ? Et acceptez-vous une base masculine de niveau B ? L'alternative est de segmenter un vrai scanner pour viser le niveau A sur les gros organes, au prix d'une étape supplémentaire.
5. **Hile rénal** : quelle disposition afficher par défaut, l'ordre classique avec avertissement, ou une disposition fréquente en dissection ?
6. **Seconde référence** : quel traité possédez-vous pour les fascias, les zones prostatiques et les abords ?
7. **Matériel** : quels ordinateur, tablette et téléphone utiliserez-vous ?

## 7. Modèle 3D propre au projet, dans le style de l'atlas

Vous avez proposé de créer notre propre système 3D à partir des planches, dans leur style. Proposition d'application :

- **Style** : rendu original inspiré des atlas peints. Oui, pour toute l'application.
- **Structures absentes des sources 3D** (fascias, plexus, petits vaisseaux) : modélisées par nous, à partir des rapports lus sur les planches et ancrées sur les organes voisins. Étiquette « schématique », niveau C.
- **Organes et gros vaisseaux** : géométrie issue de l'imagerie, conformément à votre règle 2. Une planche n'a ni profondeur ni échelle ; un organe reconstruit à partir d'elle donnerait des distances inventées.
- **Droits** : aucune planche n'est copiée, décalquée ou plaquée en texture.

## 8. Choix techniques

| Besoin | Choix | Raison |
|---|---|---|
| Application | TypeScript, React, Vite, Three.js | Fonctionne sur ordinateur, tablette et téléphone sans installation spécifique |
| Hors ligne | Application web installable (PWA) | Tout est stocké sur l'appareil après le premier chargement |
| Maillages | GLB compressé (meshopt), 3 niveaux de détail | Fluidité sur téléphone |
| Sélection, distances | `three-mesh-bvh`, distances calculées sur le maillage fin | Distance réelle entre surfaces, et non entre centres |
| Coupes | Plans de coupe avec remplissage | Axiale, coronale, sagittale, oblique |
| Données | JSON validé par schéma, un fichier par structure | Une fiche incomplète bloque la compilation |
| Traitement 3D | Python et Blender en ligne de commande | Réparation, recalage et mesures reproductibles |
| Tests | Vitest, Playwright, pytest | Données, interface, géométrie |
| Scanner (étape 6) | TotalSegmentator lancé sur votre ordinateur | Aucune image envoyée sur Internet. Pas réalisable sur téléphone |

Style : palette et rendu inspirés des atlas peints (tissus chauds, artères rouges, veines bleues, nerfs jaunes, légendes à traits fins), sans reprendre aucune planche. Les structures schématiques auront un rendu distinct.

## 9. Plan

| Étape | Contenu | Critère de sortie |
|---|---|---|
| 1 | Schéma des fiches, base des structures, index atlas par planche, tests de rapports, import et contrôle des maillages bruts | Chaque rapport testé a une source ; chaque échec est listé |
| 2 | Prototype rein, surrénale, uretère, gros vaisseaux, fascias péri-rénaux, avec fonctions de base | Tests géométriques et d'interface montrés, puis votre contrôle |
| 3 | Pelvis masculin, puis féminin | Idem, plus erreur de recalage en mm |
| 4 | Reste de l'abdomen, parois | Idem |
| 5 | Variantes, abords, scénarios opératoires | Chaque étape opératoire a une référence chirurgicale |
| 6 | Import de scanner anonymisé en local | Test réseau montrant qu'aucune donnée ne sort |
| 7 | Audit final, documentation, limites | Rapport du vérificateur indépendant |

**Dépendances.** 1 avant tout. 3 et 4 dépendent de la validation de 2. 5 dépend de 3 et 4. 6 peut commencer après 2.

**Sous-agents à l'étape 1.** En parallèle : lecteur de l'atlas (planches 240 à 330 et 331 à 399), sources et licences, anatomiste viscéral, anatomiste vasculaire et nerveux. Ensuite : ingénieur géométrie. Enfin : vérificateur indépendant, qui ne corrige rien.

**Risques principaux.**
- Un modèle source peut être faux : déjà constaté. Parade : tests avant import.
- Le modèle féminin est très incomplet. Parade : l'afficher clairement, structure par structure.
- Beaucoup de nerfs et de fascias seront schématiques. Ils ne doivent pas servir à estimer une distance de sécurité : la distance affichée portera un avertissement.
- L'atlas générique ne remplace jamais l'imagerie du patient.

## 10. Contrôle indépendant

Un sous-agent vérificateur a refait les mesures et relu les planches citées. Premier verdict : **BLOQUÉ**, 11 écarts. Tous ont été corrigés dans cette version, sauf la licence de Z-Anatomy, dont la lecture reste non recoupée. Le test direct de BodyParts3D et la section 7 ont été ajoutés après son passage : **ils n'ont pas été contrôlés par lui**, et aucun second passage n'a eu lieu.
