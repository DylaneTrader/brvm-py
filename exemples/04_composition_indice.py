"""Poids des titres dans le BRVM Composite à une date, et évolution d'un poids dans le temps.

    python exemples/04_composition_indice.py
"""

import brvm

derniere = brvm.seances()[-1]
poids = brvm.composition("BRVMC", date=derniere)
print(f"Poids dans le BRVM Composite au {poids.name:%d/%m/%Y} (10 plus lourds) :")
print(poids.head(10).map("{:.2%}".format))

historique = brvm.composition("BRVMC", debut="2024-01-01")
titre = poids.index[0]
try:
    mensuel = historique[titre].resample("ME").last()   # pandas 2.2 et plus
except ValueError:
    mensuel = historique[titre].resample("M").last()    # pandas plus ancien
print(f"\nPoids de {titre} en fin de mois (derniers mois) :")
print(mensuel.tail(6).map("{:.2%}".format))
