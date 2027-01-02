"""PER recalculé au cours d'une date, avec le dernier bénéfice par action publié.

``fondamentaux()`` ne fournit pas le PER de la source, calculé à une date inconnue : on le
recalcule ici au cours de clôture de la date choisie.

    python exemples/05_per_date.py
"""

import brvm

TICKER, DATE = "SNTS", "2026-06-30"

f = brvm.fondamentaux(TICKER).sort_values("exercice")
# Prudence : l'exercice N n'est publié qu'en N+1 ; on ne garde que les exercices clos avant l'année de la date.
annee = int(DATE[:4])
connus = f[f["exercice"] < annee]
dernier = connus.iloc[-1]

cours = brvm.cours(TICKER, fin=DATE)["cloture"]
prix = cours.iloc[-1]
print(f"{brvm.resoudre(TICKER)} au {cours.index[-1]:%d/%m/%Y} : cours {prix:,.0f} FCFA".replace(",", " "))
print(f"  BNPA de l'exercice {dernier['exercice']} : {dernier['bnpa_fcfa']:,.2f} FCFA".replace(",", " "))
print(f"  PER : {prix / dernier['bnpa_fcfa']:.1f}")
if dernier["dividende_fcfa"] == dernier["dividende_fcfa"]:
    print(f"  rendement du dividende : {dernier['dividende_fcfa'] / prix:.1%}")
