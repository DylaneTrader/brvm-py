"""Panneau de clôtures et corrélations des rendements hebdomadaires.

À la BRVM, un titre peu liquide n'échange pas tous les jours : ``panneau()`` met NaN ces jours-là.
Les rendements hebdomadaires limitent l'effet de ces trous.

    python exemples/03_panneau_correlations.py
"""

import brvm

clotures = brvm.panneau("cloture", titres=["SNTS", "ORAC"], debut="2024-01-01")
print("Séances sans échange par titre :")
print(clotures.isna().sum())

hebdo = clotures.ffill().resample("W-FRI").last().pct_change(fill_method=None).dropna()
print("\nCorrélation des rendements hebdomadaires :")
print(hebdo.corr().round(2))

print("\nVolatilité annualisée (hebdomadaire x racine de 52) :")
print((hebdo.std() * 52 ** 0.5).map("{:.1%}".format))
