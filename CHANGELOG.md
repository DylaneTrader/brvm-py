# Journal des versions

Format inspiré de [Keep a Changelog](https://keepachangelog.com/fr/1.1.0/), numérotation
[SemVer](https://semver.org/lang/fr/) : `MAJEUR.MINEUR.CORRECTIF`. Tant que la version commence par 0,
une version mineure peut changer l'API.

## [Non publié]

### Ajouté
- Paquet prêt pour PyPI sous le nom `brvm` (le nom `brvm-py` est refusé par PyPI, trop proche du
  projet existant `brvmpy`) ; le module importé reste `brvm`.
- Version lue dans `src/brvm/__init__.py` (une seule source), marqueur `py.typed`, classifieurs et
  liens du projet complétés.
- Dossier `exemples/` (cinq scripts) et tests qui les lancent.
- Intégration continue : construction du paquet, `twine check --strict` et installation de la roue
  dans un environnement vide à chaque poussée.
- Publication : contrôle que le tag de la release est égal à la version, publication sur TestPyPI par
  lancement manuel.
- `CONTRIBUER.md` : installation pour le développement, tests, procédure de publication.

## [0.1.0] : première version (non encore publiée sur PyPI)

### Ajouté
- `cours`, `indice`, `indices`, `panneau`, `seances`, `tickers`, `resoudre` : cours des actions au
  nominal le plus récent et indices publiés.
- `dividendes` : dividendes au nominal des cours, nets d'IRVM selon le profil, contrôlés (`retenu`).
- `societes`, `societe`, `fondamentaux` : fiches des sociétés et comptes par exercice.
- `composition` : poids des titres dans le BRVM Composite et les indices sectoriels à chaque séance.
- `rapports`, `chiffres` : catalogue des rapports publiés sur brvm.org et chiffres lus dans ces
  rapports.
- `infos`, `configurer`, `vider_cache` : description de l'export, source et cache local.
- `python -m brvm.api` : API JSON statique publiée sur GitHub Pages.
