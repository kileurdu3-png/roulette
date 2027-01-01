# Roulette du casino (soirée)

Projet en français. Les deux personnes qui y travaillent ne codent pas : réponses courtes, sans code.

## Adresses
- Jeu (gorgées) : https://kileurdu3-png.github.io/roulette/
- Télé : https://kileurdu3-png.github.io/roulette/tv/
- Version 1.0 à jetons, à ne pas modifier : https://kileurdu3-png.github.io/roulette/v1/

## Fichiers
- `index.html`, `tv/` : fichiers GÉNÉRÉS, ne pas les modifier à la main.
- `source/build.py` : la vraie source (page, style, jeu).
- `source/tv.js` : version pour anciennes télés Samsung. `source/musique.py` : la musique.
- `source/gorgees.js`, `chrono.js`, `tele.js`, `recap.js`, `endurance.js` : tests Playwright (`recap.js` : robot, 15 secondes de résultat, bouton Gorgées ; `endurance.js` : une vingtaine de tours d'affilée ; `mises.js` : photos de la liste des mises sur la télé, de 3 à 20 joueurs).
- `source/banc.js`, `anim.js` : temps de dessin de la page télé sur une carte graphique très lente (après `node tv.js`, avec `CHROME=<navigateur>`).
- `modeles/` : fichiers GÉNÉRÉS par Blender depuis `source/modeles/`. S'ils ne se chargent pas, le jeu garde l'ancien croupier et l'ancienne roue.
  - `croupier.py` : le croupier (sans rien), la croupière (`-- elle` : diva de casino, formes dans `croupiere.py`, robe, paillettes et bijoux dans `diva.py`), et leur version légère pour la télé (`-- tv`, `-- elle tv`).
  - `roue.py`, entouré de `roue_images.py avant` et `roue_images.py apres` : la roue, la bille, l'or et la lumière du tapis, déjà peinte dans les images.
  - `jeton.py` et `symboles.py` : images de `source/symboles/`, collées dans la page par `build.py`.
- `source/modeles/mises.py` : les petits plans du tapis du rappel des multiplicateurs (Python seul). `source/resultat.js` : photos du résultat expliqué, de 3 à 20 joueurs.
- `source/large.js` : photos de la vue large de la télé et du lancer, avec le croupier puis la croupière.
- `source/photo.js` : photos du croupier et de la table dans `source/photos/`, pour comparer avant et après.

## Construire et publier (depuis `source/`)
1. `npm install` (Playwright à installer en plus pour les tests)
2. `python3 build.py && node tv.js` (sous Windows : `PYTHONUTF8=1 python build.py`). Pour refaire le croupier, avant : `blender -b --factory-startup -P modeles/croupier.py`
3. `node gorgees.js && node chrono.js && node tele.js && node recap.js && node endurance.js`
4. `cp roulette/index.html .. && cp -r roulette/tv/. ../tv/`
5. Toujours `git pull` avant de travailler, puis pousser sur `main` ET `gh-pages`, avec le dossier `modeles/`.

## À savoir
- Pas de maître de la soirée : le croupier est un robot. 20 secondes pour miser (10 dès que tous ont misé), la roue part, le résultat reste 15 secondes, puis le tour suivant s'ouvre tout seul. Aucun joueur ne peut lancer, couper ou mettre en pause ; les réglages sont ouverts à tous.
- Mises : des gorgées (2 au plus par tour de base, réglable à 1, 2, 3 ou 5) ou un verre cul sec (1 par tour). Multiplicateur selon le nombre de numéros couverts (`RAPPORT`) : 1 numéro ×5, 2 numéros ×4, 3 numéros ×3,5, 4 numéros ×3, 6 numéros ×2,5, douzaine ou colonne ×2, couleur, pair ou moitié ×1 ; total arrondi au-dessus ; réglage Sans, Moitié (arrondie au-dessus) ou Entiers (par défaut). Gagné, on donne la mise multipliée. Perdu, on boit sa mise, doublée de 1 à 6 numéros (`perte()`) : règle "Équilibré" choisie le 2027-01-01, parce que perdre ×1 à ×5 faisait boire 13 gorgées par personne et par tour. Un verre perdu reste un seul verre, et on donne 5 verres au plus. Sans mise, on ne joue pas le tour (écrit sur la télé et le téléphone). Un multiplicateur changé pendant un tour vaut pour le suivant. Les deux se coupent dans les réglages. Chaque case du tapis porte son multiplicateur (`drawMat()`).
- Résultat : chacun voit pourquoi il donne (mises gagnées et calcul) et pourquoi il boit (mises perdues), sur la télé, le téléphone et le bouton Gorgées (`pourquoi()`).
- Version au format aaaammjj.hhmm, en bas à gauche de la télé et en bas des réglages : date de la fabrication.
- On entre dans la partie seulement en scannant le QR code : pas d'ajout de joueur à la main.
- Télé : vue large (roue, tapis, croupier) tout le temps, sauf pendant que la roue tourne, où l'on ne voit qu'elle. Le croupier et la croupière sont tirés au hasard à chaque tour, le même sur tous les écrans (`tire()`, `prend()`, `veille()`).
- Télé lente : aucune ombre ni lumière calculée sur la roue, le tapis et les jetons (`peint()`), matières simples ailleurs (`simple()`), tout est préparé au démarrage (`chauffe()`), et l'image devient moins fine tant que l'animation n'est pas fluide (`FIN`, `mesure()`).
- La table (télé) fait autorité ; les téléphones s'y connectent par des relais MQTT publics.
- Jamais de publication pendant qu'une partie tourne sans prévenir.
- Page télé : prévue pour 15 à 20 joueurs.
