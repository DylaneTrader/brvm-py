# Exemples

Scripts courts, chacun autonome. Ils lisent les données publiées (réseau requis) ; pour les lancer
sur une copie locale de la branche `donnees`, définir `BRVM_DONNEES=/chemin/vers/donnees`.

| Script | Ce qu'il montre |
|---|---|
| `01_premiers_pas.py` | dernière séance, cours d'une action, indice, fiche d'une société |
| `02_rendement_total.py` | rendement total avec les dividendes retenus, nets d'IRVM |
| `03_panneau_correlations.py` | panneau de clôtures, jours sans échange, corrélations et volatilités hebdomadaires |
| `04_composition_indice.py` | poids des titres dans le BRVM Composite, évolution d'un poids |
| `05_per_date.py` | PER et rendement du dividende recalculés au cours d'une date |

```bash
pip install brvm
python exemples/02_rendement_total.py
```

Les tests lancent chacun de ces scripts sur l'extrait de `tests/donnees` : ils restent à jour avec le
paquet.
