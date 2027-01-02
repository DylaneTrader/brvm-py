# Contribuer à brvm-py

## Installer pour le développement

```bash
git clone https://github.com/DylaneTrader/brvm-py && cd brvm-py
python -m venv .venv && source .venv/bin/activate   # Windows : .venv\Scripts\activate
pip install -e ".[test]"
pytest -q
```

Les tests lisent l'extrait de `tests/donnees` (Sonatel, Orange CI, BRVM Composite depuis 2024) : ils
ne touchent pas le réseau. Ils lancent aussi chaque script de `exemples/`.

## Organisation

| Chemin | Rôle |
|---|---|
| `src/brvm/_donnees.py` | fonctions publiques (`cours`, `dividendes`, `composition`…) |
| `src/brvm/_source.py` | téléchargement depuis la branche `donnees` et cache local |
| `src/brvm/api.py` | génération de l'API JSON statique (`python -m brvm.api`) |
| `src/brvm/_charte.py` | charte graphique de la page publique de l'API |
| branche `donnees` | fichiers CSV et `meta.json`, mis à jour chaque jour de séance par Scraper-BRVM |
| `.github/workflows/tests.yml` | tests sur Python 3.9, 3.11 et 3.13, construction et contrôle du paquet |
| `.github/workflows/api.yml` | publication de l'API JSON sur GitHub Pages |
| `.github/workflows/publier.yml` | publication sur PyPI (release) ou TestPyPI (lancement manuel) |

Règles : noms et messages en français, une fonction publique rend un `pandas.DataFrame` (ou une
`Series`, un `dict`), les montants sont en FCFA, les dates en ISO. Toute nouvelle fonction publique va
dans `__all__`, le README et le `CHANGELOG.md`, avec un test sur `tests/donnees`.

## Publier une version

Le paquet s'appelle `brvm` sur PyPI. La publication passe par le « trusted publishing » : GitHub
Actions s'authentifie auprès de PyPI, sans jeton à stocker.

### Réglage unique (une fois)

1. Sur [pypi.org](https://pypi.org), connecté à son compte : **Your account > Publishing > Add a new
   pending publisher**, onglet GitHub, avec :
   - PyPI Project Name : `brvm`
   - Owner : `DylaneTrader`
   - Repository name : `brvm-py`
   - Workflow name : `publier.yml`
   - Environment name : `pypi`
2. Facultatif, pour un essai à blanc : même chose sur [test.pypi.org](https://test.pypi.org)
   (compte séparé), avec l'environnement `testpypi`.
3. Sur GitHub, **Settings > Environments** : les environnements `pypi` et `testpypi` sont créés au
   premier lancement ; on peut y exiger une approbation manuelle.

### À chaque version

1. Mettre à jour `__version__` dans `src/brvm/__init__.py` (c'est la seule source de la version).
2. Déplacer les entrées « Non publié » de `CHANGELOG.md` sous le nouveau numéro, avec la date.
3. Pousser sur `main` et attendre que le workflow **Tests** soit vert (il construit et contrôle déjà
   le paquet).
4. Essai facultatif : **Actions > Publication PyPI > Run workflow** publie sur TestPyPI, puis
   `pip install -i https://test.pypi.org/simple/ --extra-index-url https://pypi.org/simple/ brvm`.
5. Créer une release GitHub avec le tag `vX.Y.Z` (égal à `__version__`, sinon la publication
   s'arrête) : le workflow publie sur PyPI.

Une version publiée sur PyPI ne peut pas être remplacée : en cas d'erreur, publier un correctif
(`X.Y.Z+1`).
