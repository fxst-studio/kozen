# Audit des images LF01 « Every Level of a Scammer » (2026-12-03)

Auditeur indépendant. J'ai regardé les 30 images (avec zoom sur les mains, les monocles, les accessoires), les 6 planches Grok, les 5 fiches, le script, la liste des plans et method.md + prompts/.
Planche visuelle : `audit-planche.jpg` (cadre vert = OK, jaune = défaut mineur, rouge = à refaire ; cercles rouges = défaut ; bandeau « ÂGE » = rupture d'âge).

**Bilan : 11 OK · 16 défaut mineur · 3 à refaire.** Grok : 1 OK · 3 défaut mineur · 2 à refaire.
Pas de filigrane Gemini (coins vérifiés). Les enseignes japonaises du décor sont du décor, pas un défaut.

## (a) Tableau image par image

Rappel des fiches : Zenibako = tête ronde (pas en œuf), cravate **brune foncée**, monocle sur **son œil gauche** (à droite de l'image quand il nous fait face). Mokume = cure-dent (pas cigarette). Tetsu = costume noir, chemise noire, **cravate noire**, lunettes rondes noires, tasse rose. Velvetta = chignon gris + épingles dorées, lunettes œil-de-chat **grises**, fourrure violette, éventail noir à losange doré.

| Image | Verdict | Âge | Défaut précis | Ce qu'il faut corriger |
|---|---|---|---|---|
| 1-07 | défaut mineur | – | La balle est encore pincée dans les doigts, mais il y a déjà des traces de rebond sur la caisse. Pas de main de Mokume qui serre le poignet (script : « Mokume squeezes »). | Balle en l'air sous les doigts, main de Mokume sur le poignet ; ou effacer les traces de rebond. |
| s03_v4 | défaut mineur | – | La retouche n'a pas donné la prise demandée (balle entre index et majeur) : prise floue, doigts fondus. Les traces de rebond de 1-07 sont restées. | Refaire la retouche en partant d'une image sans traces de rebond ; décrire la main doigt par doigt. |
| 1-09 | défaut mineur | Kozen ~20 ans (script 14) | Visage effrayé (sueur, bouche ouverte) au lieu d'émerveillé ; lumière néon froide alors que la liste dit « flashback, lumière chaude ». Pièce et tenue OK. | Expression émerveillée, lumière dorée chaude. |
| 1-10 | défaut mineur | Kozen ~20 (script 14) | Une trace dorée avec étincelle flotte à droite derrière lui, sans lien avec la pièce. Bouche ouverte (dents) alors que « mouth closed » était demandé pour la paire de bouche. | Effacer la trace ; refaire la version bouche fermée. |
| 1-11 | OK | Kozen ~20 (script 14) | Rien à signaler (poisson qui vole = voulu). | – |
| 1-13 | défaut mineur | Kozen ~20 (script 14) | Les deux complices tiennent **un seul billet ensemble** ; Kozen a la main ouverte mais ne reçoit rien. Billet japonais (yen) alors que le film parle en dollars. | Chaque complice tend un billet vers la main de Kozen ; billets en dollars. |
| 2-01 | **à refaire** | – | **2 monocles** : un sur l'œil, un qui s'envole sur sa chaîne (le mot « monocle popping » du prompt). Enveloppe géante (plus grande que son torse) et loin de ses pieds. | Un seul monocle ; enveloppe taille réelle, posée devant ses chaussures. |
| 2-02 | OK | – | Tetsu conforme à la fiche, tasse rose bien tenue. | – |
| 2-04 | défaut mineur | Kozen ~20 (script 16) | Tetsu n'a pas de cravate (il en a une en 2-02 et 2-06). | Ajouter la cravate noire. |
| 2-06 | OK | – | Conforme. (Même ruelle que L1, voir causes.) | – |
| 2-07 | défaut mineur | – | Jambes fusionnées : une seule jambe visible avec deux chaussures l'une sur l'autre. Même décor que 2-01 et 2-09. | Course avec deux jambes lisibles ; autre rue (devant la banque). |
| 2-09 | OK | – | Conforme (enveloppe pleine de papier journal). Décor identique à 2-07 : plans consécutifs très proches. | Optionnel : cadrage plus serré pour varier. |
| 2-10 | défaut mineur | Kozen ~20 (script 16) | C'est le décor exact de 1-10, avec **la même trace dorée parasite**. Le script dit « trois rues plus loin », on voit la même rue. | Nouvelle rue (de jour ou autre quartier), sans la trace. |
| 2-11 | défaut mineur | – | Style différent : gros contour noir, aplats « BD occidentale », pas le trait fin anime. Il tient un journal entier ouvert, pas « une seule page ». Cure-dent OK. | Refaire dans le style des autres ; une seule feuille (sports) tenue du bout des doigts. |
| 3-01 | OK | – | Tetsu déguisé, tasse rose dans la poche : conforme. | – |
| 3-03 | OK | – | Déguisement conforme (écharpe, lunettes, carte vierge). | – |
| 3-04 | OK | – | Conforme. Jambe arrière un peu étirée, acceptable. | – |
| 3-05 | défaut mineur | – | Crâne en œuf (plus haut que la fiche), **cravate dorée** (fiche : brune), moustache plus brune. | Tête ronde, cravate brune foncée, fiche jointe. |
| 3-06 | **à refaire** | **Zenibako enfant/bébé** | Zenibako est rapetissé en enfant (moitié de la taille de Tetsu, visage de bébé, proportions chibi). Rupture d'âge et d'échelle dans le même niveau (3-05, 3-08 = adulte). Sa cravate redevient sombre. | Zenibako adulte, taille de la fiche (épaules à hauteur de la poitrine de Tetsu assis). |
| 3-08 | défaut mineur | – | Même crâne en œuf + cravate dorée que 3-05. Le violon « pas cher et rayé » ressemble à un beau violon brillant : la chute ne se lit pas. | Tête ronde, cravate brune ; violon terne, rayé, une corde cassée. |
| 3-09 | OK | – | Velvetta très fidèle à la fiche. | – |
| 4-01 | OK | – | Boîte belle. Détail : une seule fente sur le dessus (le script dit une fente de chaque côté). | Optionnel. |
| 4-02 | défaut mineur | **Kozen rajeunit** (~17, script 22) | Kozen a l'air plus jeune qu'au niveau 3. Lunettes de Velvetta violettes (fiche : grises). | Kozen au moins aussi âgé qu'en L3 ; lunettes grises. |
| 4-03 | défaut mineur | **Zenibako bébé + Kozen ~17** | Monocle sur **son œil droit** (côté inversé). Tête de Zenibako énorme, visage de bébé, très différent de 4-07. | Monocle œil gauche ; visage adulte de la fiche. |
| 4-04 | défaut mineur | **Zenibako bébé + Kozen ~17** | Mêmes défauts que 4-03, et cadrage copié de 4-03 (Kozen identique au pixel près) : deux plans qui se suivent presque pareils. | Monocle œil gauche, visage adulte ; plan plus serré sur les billets et les larmes. |
| 4-05 | OK | – | Coupe de la boîte claire, même décor que 4-01. | – |
| 4-07 | défaut mineur | **Zenibako adulte ≠ 4-03/4-04** | Monocle sur son œil droit (inversé). Ici le visage est adulte : il ne ressemble plus au Zenibako de 4-03/4-04. | Monocle œil gauche ; un seul visage de Zenibako pour tout le niveau. |
| 4-08 | OK | – | Mokume conforme (cure-dent, badge, menottes). | – |
| 4-09 | défaut mineur | – | Le décor saute du bureau (4-08) à la ruelle de nuit du niveau 1. Style gros contour comme 2-11. Main et menottes OK. | Même bureau que 4-08 ; trait fin anime. |
| 5-03 | **à refaire** | **Kozen ~18 (script 25)** | Kozen porte la veste + T-shirt des niveaux 1–4 au lieu du **costume blanc** du niveau 5. Pas de tableaux de courses ni de téléphones : on dirait un salon de thé, pas une salle de paris. | Costume blanc 3 pièces, baskets rouges ; tableaux de courses à la craie, téléphones ; Kozen plus mûr. |

### Clips Grok (planches 6 i/s)

| Clip | Verdict | Défaut | Correction |
|---|---|---|---|
| 1-10 | défaut mineur | Dans la main, la pièce devient par moments un amas doré flou (plusieurs pièces). Visage stable. | Garder les passages où la pièce est nette, ou relancer avec « one single coin, same shape all along ». |
| 1-10b | OK | 4 images, pièce et visage stables. | – |
| 2-07 | **à refaire** (déjà rejeté) | La mallette devient un sac plat, les pièces disparaissent après ~1 s, la rue change. | Ne pas utiliser. |
| 3-04 | défaut mineur | Après ~3 s, les verres des lunettes grossissent en spirales, une lentille devient blanche, la mèche dorée bouge. | Utiliser seulement 0–3 s. |
| 4-04 | **à refaire** | Le monocle **disparaît** pendant ~1 s (deux yeux verts nus), puis revient sur l'autre œil ; le visage s'arrondit. | Relancer avec « monocle stays on his left eye the whole time », ou couper avant 0,3 s. |
| 4-07 | défaut mineur | Le monocle change d'œil d'une image à l'autre ; la boucle sur la tête se transforme en feuille de papier. | Garder un passage court et stable, ou relancer. |

## Section « âge » (demande du propriétaire)

**Ruptures trouvées :**
1. **Kozen L1–L2 (14 et 16 ans) a l'air d'avoir ~20 ans** (1-09, 1-10, 1-11, 1-13, 2-04, 2-10). La fiche le dessine adulte et aucun prompt ne donne son âge.
2. **Kozen rajeunit en L4–L5** (4-02, 4-03, 4-04, 5-03 : ~17–18 ans) alors que le script dit 22 puis 25. Il fait plus vieux en L3 (19 ans) qu'en L4 : l'âge recule.
3. **Zenibako change d'âge dans le même niveau** : adulte ~50 ans en L2 et en 3-05/3-08, enfant chibi en 3-06 ; visage de bébé en 4-03/4-04, puis de nouveau adulte en 4-07.
4. Mokume : stable (~40–45 ans en 2-11, 4-08, 4-09). Velvetta : stable (~70 ans en 3-09, 4-02). Tetsu : stable (~30–35 ans).
5. À signaler (script, pas image) : Mokume « prend sa retraite demain » au niveau 8, 46 ans après le niveau 1. S'il a ~40 ans au niveau 1 (fiche), il en a ~86 au niveau 8. Il faut soit le rajeunir au départ, soit accepter un âge « cartoon ». Je propose la seconde option ci-dessous (vieillissement visible mais pas mathématique), à valider par Ryan.

**Fiche des âges proposée (âge apparent, à copier dans chaque prompt) :**

| Niveau | Kozen | Zenibako | Mokume | Tetsu | Velvetta |
|---|---|---|---|---|---|
| L1 | 14 : ado, visage plus rond, plus petit, veste blanche trop grande (manches sur les mains) | ~50 (fiche) | ~40 (fiche) | – | – |
| L2 | 16 : ado, veste encore trop grande | ~50 (fiche) | ~40 (fiche) | ~30 (fiche) | – |
| L3 | 19 : jeune adulte, veste mieux ajustée | ~50 (fiche) | ~42 | ~32 | ~70 (fiche) |
| L4 | 22 : **= fiche** | ~52 | ~43, premières mèches grises | – | ~70 (fiche) |
| L5 | 25 : costume blanc, traits plus fermes | ~55 | ~45 | ~35 | ~72 |
| L6 | 31 : costume blanc, plus sûr de lui | ~60, quelques rides | ~50, tempes grises | – | – |
| L7 | 35 : costume blanc, cernes | ~62 | ~52 | ~38 | ~75, plus fatiguée |
| L8 | 60 : cheveux gris, mèche dorée pâle, veste de cuisinier, baskets rouges | ~80+ : « petit vieux rond », cardigan doré, même monocle | ~75 : très grand, moustache blanche, même manteau vert | (hors champ ; ~60 s'il apparaît) | (lettre seulement) |

Règle : **dans un même niveau, chaque personnage a exactement le même visage, le même âge et les mêmes vêtements.** Entre deux niveaux, l'âge ne change que selon ce tableau. Il faut une **fiche Kozen ado (14–16 ans)** et une **fiche Kozen 60 ans**, et pour les personnages âgés au L8, une fiche par âge, faites avant les plans.

## (b) Causes racines

1. **Descriptions écrites de mémoire + « exactly as earlier in this chat »** (q3.js / prompts.py : `Z = "bald egg-shaped man…"`, `M = "…cigarette…"`, `V` sans chignon ni lunettes). Résultat : crâne en œuf et cravate dorée (3-05, 3-08), Zenibako qui change de visage (3-06). La fiche n'était pas jointe et le long chat (40+ images) a dérivé : Gemini ne se rappelle plus la fiche.
2. **Le côté du monocle n'est jamais écrit.** Le prompt dit « exactly ONE monocle », sans dire quel œil. Gemini et Grok le mettent au hasard (4-03, 4-04, 4-07, Grok 4-04 et 4-07). Le mot « his monocle popping in surprise » (2-01) a créé un **deuxième** monocle.
3. **Aucun âge dans les prompts.** `K` décrit cheveux et vêtements mais pas l'âge ; la fiche dessine Kozen à ~22 ans, donc L1–L2 ont l'air trop vieux. Le nouveau chat du niveau 4 (2 images de style jointes) a donné un Kozen plus doux et plus jeune, et un Zenibako « bébé ». Les mots comiques (« tears of joy », « huge comic anime tears ») poussent Gemini vers le chibi.
4. **Mauvais placeholder dans le prompt.** 5-03 utilise `{K}` (veste L1–L4) au lieu de `{KS}` (costume blanc). Le prompt 5-03 ne parle ni des tableaux de courses ni des téléphones. L'image fait ce que dit le prompt, pas ce que dit le script.
5. **Retouches en chaîne dans le même chat.** Gemini repart de l'image précédente : la même ruelle revient dans 1-07, 1-10, 1-13, 2-01, 2-06, 2-07, 2-09, 2-10 et même 4-09 (niveau 4 !). La trace dorée de 1-10 est recopiée en 2-10, les traces de rebond de 1-07 en s03_v4. La retouche « keep everything identical except the grip » a tout gardé… y compris la mauvaise prise.
6. **Style décrit par « same style as the images earlier in this chat »** (TAIL de q3/q4), sans image de style jointe pour chaque demande. Selon l'image que Gemini prend comme modèle, on obtient le gros contour BD (2-11, 4-09) au lieu du trait fin anime.
7. **Mots du prompt ignorés ou ambigus**, et pas de contrôle mot à mot : « a single page » (2-11 : journal entier), « handing banknotes back to Kozen » (1-13 : billet entre les deux complices), « mouth closed » (1-10 : bouche ouverte), « warm » absent du prompt 1-09.
8. **Grok : prompt d'action court sans verrou d'accessoires.** Rien ne dit « le monocle reste sur l'œil gauche », « une seule pièce », « la mallette garde sa forme ». Les accessoires dérivent après 1–3 s.

## (c) Règles correctives pour les niveaux 5 à 8 (une ligne, vérifiables)

1. Chaque prompt contient l'**âge écrit en chiffres** de chaque personnage, pris dans la fiche des âges ci-dessus (ex. « Kozen, 25 years old »).
2. Chaque prompt dit « **monocle on his LEFT eye (right side of the image when he faces us), only one monocle** » ; jamais « monocle popping » ou « monocle falling ».
3. Les descriptions sont **copiées mot pour mot depuis un fichier unique** (`cast.txt`), avec la tenue du niveau (L5–L7 = `{KS}` costume blanc) ; un script vérifie qu'aucun prompt L5–L7 n'utilise `{K}`.
4. **Un nouveau chat par niveau**, avec dans le premier message les fiches + 1 image de référence de style (trait fin anime) ; jamais plus de 20 images par chat.
5. **Le décor de chaque scène est nommé et joint** (une image de décor par lieu) ; une image n'est acceptée que si son décor est celui du plan d'avant dans la même scène.
6. **Pas de retouche en chaîne** pour une nouvelle scène : une scène nouvelle = nouvelle demande sans image précédente ; une retouche décrit l'image source et doit retirer explicitement ce qui ne va plus (traces, effets).
7. Chaque image est contrôlée sur une **grille de 8 cases** avant d'être acceptée : visage, âge, vêtements, accessoire signature (côté du monocle, tasse rose, pièce, éventail), nombre de personnages, mains, décor = plan précédent, mots clés du script (ex. « une seule page »).
8. **Deux plans qui se suivent ne partagent pas le même cadrage** : changer la valeur de plan (large / moyen / gros plan) ou l'angle à chaque image.
9. **Grok** : le prompt d'action finit par « keep the monocle on his left eye, keep every prop the same shape, no new objects » ; chaque clip est vu à 6 i/s, et on ne garde que la partie stable (noter la seconde de coupe).
10. Les ruptures d'âge sont vérifiées à la fin de chaque niveau sur une **planche par personnage** (tous ses visages du niveau côte à côte) avant de passer au niveau suivant.
