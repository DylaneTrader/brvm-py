"""Rendement total d'une action : variation du cours plus dividendes retenus, nets d'IRVM.

Seuls les dividendes contrôlés (``retenus=True``) sont crédités, au jour du détachement.

    python exemples/02_rendement_total.py
"""

import pandas as pd

import brvm

TICKER, DEBUT, FIN = "ORAC", "2024-01-01", None

cours = brvm.cours(TICKER, debut=DEBUT, fin=FIN)["cloture"]
div = brvm.dividendes(TICKER, profil="particulier", retenus=True)
div = div[(div["date_detachement"] > cours.index[0]) & (div["date_detachement"] <= cours.index[-1])]

# Dividende versé par séance (ramené à la séance de cotation suivante si le détachement tombe un jour sans échange)
verse = pd.Series(0.0, index=cours.index)
for _, d in div.iterrows():
    jour = cours.index[cours.index >= d["date_detachement"]][0]
    verse[jour] += d["montant_net_fcfa"]

# Rendement de chaque séance, dividende réinvesti au cours de clôture
rendement = (cours + verse) / cours.shift(1) - 1
valeur = 100 * (1 + rendement.fillna(0)).cumprod()

prix_seul = cours.iloc[-1] / cours.iloc[0] - 1
total = valeur.iloc[-1] / 100 - 1
print(f"{brvm.resoudre(TICKER)} du {cours.index[0]:%d/%m/%Y} au {cours.index[-1]:%d/%m/%Y}")
print(f"  cours seul       : {prix_seul:+.1%}")
print(f"  rendement total  : {total:+.1%}  ({len(div)} dividende(s) crédité(s))")
