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
- `source/gorgees.js`, `chrono.js`, `tele.js` : tests Playwright.

## Construire et publier (depuis `source/`)
1. `npm install` (Playwright à installer en plus pour les tests)
2. `python3 build.py && node tv.js`
3. `node gorgees.js && node chrono.js && node tele.js`
4. `cp roulette/index.html .. && cp -r roulette/tv/. ../tv/`
5. Toujours `git pull` avant de travailler, puis pousser sur `main` ET `gh-pages`.

## À savoir
- La table (télé) fait autorité ; les téléphones s'y connectent par des relais MQTT publics.
- Jamais de publication pendant qu'une partie tourne sans prévenir.
- Page télé : prévue pour 15 à 20 joueurs.
