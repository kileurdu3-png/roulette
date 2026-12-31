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
- `source/gorgees.js`, `chrono.js`, `tele.js`, `recap.js`, `endurance.js` : tests Playwright (`recap.js` : robot, 15 secondes de résultat, bouton Gorgées ; `endurance.js` : une vingtaine de tours d'affilée).
- `modeles/croupier.bin` : le croupier, fichier GÉNÉRÉ par Blender depuis `source/modeles/croupier.py`. S'il ne se charge pas, le jeu garde l'ancien croupier.
- `source/photo.js` : photos du croupier et de la table dans `source/photos/`, pour comparer avant et après.

## Construire et publier (depuis `source/`)
1. `npm install` (Playwright à installer en plus pour les tests)
2. `python3 build.py && node tv.js` (sous Windows : `PYTHONUTF8=1 python build.py`). Pour refaire le croupier, avant : `blender -b --factory-startup -P modeles/croupier.py`
3. `node gorgees.js && node chrono.js && node tele.js && node recap.js && node endurance.js`
4. `cp roulette/index.html .. && cp -r roulette/tv/. ../tv/`
5. Toujours `git pull` avant de travailler, puis pousser sur `main` ET `gh-pages`, avec le dossier `modeles/`.

## À savoir
- Pas de maître de la soirée : le croupier est un robot. 20 secondes pour miser (10 dès que tous ont misé), la roue part, le résultat reste 15 secondes, puis le tour suivant s'ouvre tout seul. Aucun joueur ne peut lancer, couper ou mettre en pause ; les réglages sont ouverts à tous.
- La table (télé) fait autorité ; les téléphones s'y connectent par des relais MQTT publics.
- Jamais de publication pendant qu'une partie tourne sans prévenir.
- Page télé : prévue pour 15 à 20 joueurs.
