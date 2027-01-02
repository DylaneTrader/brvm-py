"""Premiers pas : lire les cours d'une action, un indice et la fiche d'une société.

    python exemples/01_premiers_pas.py
"""

import brvm

info = brvm.infos()
print("Dernière séance :", info["derniere_seance"], "(close)" if info.get("derniere_seance_close") else "(provisoire)")

sonatel = brvm.cours("SNTS", debut="2026-01-01")
print("\nSonatel depuis le 1er janvier 2026 :")
print(sonatel[["ouverture", "plus_haut", "plus_bas", "cloture", "volume_titres"]].tail())

composite = brvm.indice("BRVMC")
print("\nBRVM Composite, dernière valeur :", composite["cloture"].iloc[-1])

fiche = brvm.societe("ORAC")
print("\nOrange CI :", fiche["nom"], "|", fiche["pays"], "|", fiche["secteur"])
