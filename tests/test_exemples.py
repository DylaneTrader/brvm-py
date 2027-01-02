"""Chaque script de exemples/ tourne sans erreur sur l'extrait de tests/donnees."""

from __future__ import annotations

import os
import subprocess
import sys
from pathlib import Path

import pytest

RACINE = Path(__file__).resolve().parents[1]
EXEMPLES = sorted((RACINE / "exemples").glob("*.py"))


@pytest.mark.parametrize("script", EXEMPLES, ids=[p.name for p in EXEMPLES])
def test_exemple(script, tmp_path):
    env = dict(os.environ, BRVM_DONNEES=str(RACINE / "tests" / "donnees"), BRVM_CACHE=str(tmp_path))
    src = str(RACINE / "src")
    env["PYTHONPATH"] = src + os.pathsep + env["PYTHONPATH"] if env.get("PYTHONPATH") else src
    r = subprocess.run([sys.executable, str(script)], env=env, capture_output=True, text=True, timeout=120)
    assert r.returncode == 0, r.stderr
    assert r.stdout.strip()


def test_version_du_paquet():
    import brvm

    assert brvm.__version__.count(".") == 2
    assert all(hasattr(brvm, nom) for nom in brvm.__all__)
    assert (RACINE / "src" / "brvm" / "py.typed").exists()
