"""Charte graphique de la page de l'API, commune avec BRVM Analytics et FinanceMatrix.

Bleu marine royal, accent fruit du serpent, neutres froids, Cambria : mêmes valeurs que le thème Streamlit
(``.streamlit/config.toml``) et ``styles.py`` de ces applications. L'emblème (le taureau du logo) est
embarqué en PNG base64 pour que la page reste un seul fichier.
"""

EMBLEME_CLAIR = "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAEAAAABACAMAAACdt4HsAAAAkFBMVEVwoPezzPqv2vvT4fzT4v3N3vyOs/qIq/bN4fi4z/t///8A//8pZfQAMfeLsvx8pfiIsftMevN8p/i4uLhqtLSpyf///78AAKoAf39/f39VVaq//7//f///qv8AAAD09v7///+QtfyFq/jk7P3Z5v2+vv/Y5f0AAP+rxfvZ5vzj7f3I2fzY5v2Stfp/f/+qqv+B7BwfAAAAMHRSTlMYWhuZ7F9ZHw+pAgEPBsv9lxBcAwP/BAMCAgMEAgMA/QL7/fb4BLAC/s7Rb5EwAgPKWG00AAAEXUlEQVR42tVX2XKjSgztjSWAnTi5M3NXtTD7/v9/N+puvIBxham8zFVVYhdGB+lIOmoYfNHYbw2AU/EVgBG/FgG5M++FAa6v7gRAYH2mufjM/xkAgt/qbP18EC/B+tI2wAgs19qHEBHQ2BTRn4BB830ACFJrupmsur8udb8LIMYflIDK+s7rm77j0guCQQiv1FrujKCie+s0z3OdfzP/M5UbI1rhYx8HglJQdVrrrH49n1Ot0rquc10miDurEGTaWabS8ysBme/lQxGeAFRY8VwpC6B0llIIhFDyCuJdfRAjlCZoNQeRUwi5T7fiuLOREDx9Z6quzxnxL/bPQgxDX14BcgLQkuGvDBMD20sXhFxRC33/FQBRSb2wfFgXAMeIsb+flRHF0r+5DhZGE2PTH5/2QXnvnvHHKWRs8P23t2dVWAbQX6UgJk/fOB6P55Tsnd2ldMcA9AuALoG/3C8T+OnFCIFtp0By1C4AaB7nEOIoIE9n1t8BfIgCBYfxGky4pNCT2pEYE3lv6c2/sBG4AStLCLcbkTjotEwE6TyRd+/P5ipUXPaStGIGCMBf+uvsxegTdXLgXxJIjy5/RpoVuJJ1xJCbJD9bAWiSkuYEzBBonn3zB5OG67nS9XqEwI1/9gDC34/O/Uifx2Dmn9meaYw/fcMC4cBd1KQ/S1Nn6/7m/8nM86NLJ47AfaV5YvzpwnCZgfqsVkRY98Aopj+4dGcOTm1DnTqRe8L7W+QpCdnCvh3fBsoxWuwow0FJRQ6J4gNftE+WvqYLImhTwsRmoq4AE4jMrpsTb9bUGzm+bycQG8sVodMDVKxbu1sazvdZ8GlD0yyA7MpMbxjRdr6rBb+26j1AAfzaK5+EoAT8uxFBxUwjth3fCEHds5DnLUN81MSKRsEXyWp+WvlAY/1KwvLfhqjGaCdyoWG67F0lz7dKKuoLcWnAhSrHU1HgYdl30rtEcKOmTh+3+0WRImBLDtvhgQOzJhvibBNgraJaD71rZwfQlL3tUsVg3AbAlYhpebI52HlovYRUxyA+TSGkdpqL1cwtyW1Mda1zafZyiJRUe8JtgBGCq4Afqhkr9KyuNIlZdPQIf5a1DYBoGuY5FIaOORvppKq0ostgaDQ10rgFMBZzFynq9uqyVFoxeW4Gv5tNMzisje2MMYj3F8M0N6o2zWtVUjA2Lk6KMet8A8Xmeme+AfAqqzO0l41bezCRDxeAqnTjOD0CRMH7e0DZmlRH11NBY/mOCI+y8azSEqgaNg/bzGw3brbCfCzGAgbqyrLCKURpOPgH0ABsyoFN4cNMchdeS+wytjrf28qEAjtiqKhgU5Hcacinz0OSnE4mpsTQ0CfMnnOaT95YKhaY25Qsy6ZpW2XNDUDTZG618oE9PY3JVu+ynE5J8RYAl/Sc7DPvtpFdgPE2idWBDSLkvCPz5MvVpNfJruNcCMEO1VMOcN/bHZ1z4+evfTiOI8maNbyZuyDoR/y/vjvvsp/sfMybGRUzGAAAAABJRU5ErkJggg=="
EMBLEME = "data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAEAAAABACAMAAACdt4HsAAAAkFBMVEVunecuXo8xYZMTK3gbTHZmktoRWWFQZ61IdrBqluAmZqeQrvsAAP8fUHx6f/is0v8zY5d4eHgALT14o/NGdK4dTXYfL7l////Q3v+Fr/wAJj5AbaVVqqoAf/9TgrOAqfz/AAD/f/8AAAABM1EALUoVRm5xm+f9//94pPQMPWEXSXEAf38pWYlLd7QA//8lVoQxaDN5AAAAMHRSTlMgn2cDoe4IGFlaDRUB4gYT9gIEl6daAwILW/7+AwJi/gECAP799vwE+vnQAvv9Ac//yBzgAAAEvUlEQVR42tVXZ7PqOAyV7fQKt7+yzQXHqf//361sk0BImMt978uuZsgAiY4lHbUA/02B/zTAGGe/A3D8TQsqzmv6Alz/IkDHgag+yYtftKDjaSnKzc2YAB8fAWAclFQpjxjHD+MsrqoqijgcKM8eAYg4EVIk9usqBkQQvPc5QMF1K83BBPSVTIRSQgEgzigxIngIgDNNhBjCw6EXfXjoe6Xspe+FoOjeAwBHGwPRD+GAOM2pCcUhHIZBCVIX+iEWKg7l9+9SoJg+PDWDNAKjgiQUD+aBpiXab6UXKjyFQihFUr3RvwPQcaLQaIcghVRoQpnm7sajAFQZ6TywEP0wnFSAefSVWgBiU8EDKAegu6/UwpvNmlmkKg8l+VoxxXoxwCJIiYVx44Gu3qsqvgMQ81hd9JGCMp+rSFc5VACfWMB4IK71k81zOUCeps/P91iIr/WxAubzRw6QWsUQ0wslvQAUV0n+tDJACprPJQA8bZxm05xOpwbuVWPeXgOohCTnEI4VnBax+h4gZhmPk6WPVl1k1hYEygdxRJjn5krfWeDdI8FSqYzTVQgEoYLoN64xm+F5Vvf2Owt0QgJiAnTdScbTFYfIAhGGWicgbc7nN6E/3dZnTpzB53Y3on6/1sdqELKtZ3V7mfXxwlz/kyL4mOdBWtoKNDcgIvkWenXL4KyPV6TMTOhmjuyPzPpj7ZcmvHFD9l79OT2C1X+feWU8SSaVaIxl7KrQK8pD00u5ItOp47ljgemTL6lc8I9pwr/tJK0TopYaCptBrIw4hVa9eucLc7MLpeaYCGj8dFHHL2ETrgLxYln86QJ16awQ8UwlttnXSSnEjc3Yji8/zSvPtqMWnrB74QzO6WTELXlDg+34gkeB8V0AnEDW9VvaXNhOCxdYEXxn4UBQT5tQRmwQhtO1CW21s3WAtsQZ1dLUbE1A6sOLPX2bb/s6uFL4M/64qZ82OPsQXkVEBZztAPhho8m6BxEXeAswN/fDX4OoNgjWgiJjjOl2DUAXC5Yo/ghxPWD7bb1y4/jahRhDcomBdJ9etJvpCHMXzVYkSAOBT2cHYEpCWjseyk0YF4BoHiHndAxqZYva0dhiqXFtEe+6EC0kqMkHw1DrlBx+yJLk7gkcNdhU9veDbg6BSmqtPZaKE0xPpSY8PSsQIFXYtJ52Z+MRoHXmK9e7Ix824ocDcbWLi18pWxh3E6l64q82Dc2EZVn4qSaRB0Z9q3zyS5PYrmgOQOO0+vaCT06JDfGRxy6niW3ZJdJh97Ijliz+Wd4Z75BaAKrdBtMVmXUHCe+wTIytQdxUHQWK7lnwjrMS0Gqcn9HxvOZij8V4/+FHJC3YyDXa0m72ZAcAdrolxm2Q2grOBesv0TyO/iHnGGCi757vXYiwIxjK2IUi6ndCu+ZIE/Ms/ptOSc12V5yjfwxXczzno67rHHKoW5eLtXO9/eR9QQPY0p1IEEworROXStNhMn60ppDXd7e5Utlu6jqiXGRercT5h8E9bbvmOgBKplYhhlFiV5TCW6qdAgpFsR9ErWt8GUhTivJKXshZXsgrvijQJM1iwAK5G4MsevANk433F83x2HWx7WuMvWXRWezvN8ayn1131P/Xd+eH5F9wiuwMIHY2sQAAAABJRU5ErkJggg=="

CSS = """
:root {
  --primary-100: #F2F5FF; --primary-200: #B9CCFE; --primary-300: #7EA7F9; --primary-400: #4284EB;
  --primary-500: #0C64CF; --primary-600: #0456A4; --primary-700: #01467A; --primary-800: #003250;
  --primary-900: #001A26;
  --neutral-100: #FAFAFC; --neutral-200: #E7E8ED; --neutral-700: #686D71;
  --ombre: 0 2px 4px rgba(0, 50, 80, .07), 0 6px 16px rgba(0, 50, 80, .07);
  --serif: Cambria, Georgia, "Times New Roman", serif;
  --mono: ui-monospace, "SFMono-Regular", Consolas, "DejaVu Sans Mono", monospace;
}
* { box-sizing: border-box; }
body {
  margin: 0; font-family: var(--serif); font-size: 18px; line-height: 1.55; color: var(--primary-900);
  background: linear-gradient(180deg, var(--neutral-100) 0%, var(--primary-100) 100%) fixed;
  background-color: var(--neutral-100); -webkit-font-smoothing: antialiased;
}
a { color: var(--primary-500); }
a:hover { color: var(--primary-700); }
:focus-visible { outline: 2px solid var(--primary-400); outline-offset: 2px; }
code, pre { font-family: var(--mono); font-size: .82em; }
.conteneur { width: 100%; max-width: 1080px; margin: 0 auto; padding: 0 32px; }
@media (max-width: 640px) { .conteneur { padding: 0 16px; } body { font-size: 17px; } }
.barre-haut {
  position: sticky; top: 0; z-index: 10; color: #fff; background: rgba(0, 26, 38, .94);
  -webkit-backdrop-filter: blur(16px) saturate(180%); backdrop-filter: blur(16px) saturate(180%);
  border-bottom: 1px solid var(--primary-700);
}
.barre-haut .conteneur { display: flex; align-items: center; justify-content: space-between; height: 60px; gap: 16px; }
.marque { color: #fff; text-decoration: none; font-size: 1.25rem; font-weight: 700; display: flex; align-items: center; gap: 10px; }
.marque b { color: var(--primary-300); }
.logo { display: block; width: 34px; height: 34px; flex: none; }
.barre-haut nav a { color: var(--primary-200); text-decoration: none; border: 1px solid var(--primary-700); padding: 4px 12px; border-radius: 999px; }
.barre-haut nav a:hover { color: #fff; }
.hero {
  color: #fff; padding: 56px 0 60px;
  background: radial-gradient(1000px 460px at 85% -10%, var(--primary-700) 0%, transparent 60%),
              linear-gradient(160deg, var(--primary-900) 0%, var(--primary-800) 100%);
}
.surtitre { text-transform: uppercase; letter-spacing: .12em; font-size: .78rem; color: var(--primary-300); margin: 0 0 12px; }
h1, h2 { margin: 0; line-height: 1.15; font-weight: 700; }
.hero h1 { font-size: clamp(2rem, 4.2vw, 3.1rem); letter-spacing: -.02em; margin-bottom: 16px; }
.chapo { font-size: 1.15rem; color: var(--primary-100); max-width: 64ch; margin: 0; }
.chapo strong { color: #fff; font-variant-numeric: tabular-nums; }
main { padding: 48px 0 64px; }
h2 { color: var(--primary-800); font-size: 1.55rem; letter-spacing: -.012em; margin: 0 0 14px; }
.carte { background: #fff; border: 1px solid var(--neutral-200); border-radius: 10px; box-shadow: var(--ombre); padding: 22px 24px; margin-bottom: 24px; min-width: 0; }
.defile { overflow-x: auto; }
table { border-collapse: collapse; width: 100%; font-variant-numeric: tabular-nums; }
th, td { text-align: left; padding: 8px 10px; border-bottom: 1px solid var(--neutral-200); }
th { color: var(--neutral-700); font-weight: 600; font-size: .9rem; }
tr:last-child td { border-bottom: 0; }
td code { background: var(--primary-100); color: var(--primary-800); padding: 2px 6px; border-radius: 6px; }
.codes { color: var(--neutral-700); }
pre { background: var(--primary-900); color: var(--primary-100); padding: 16px 18px; border-radius: 10px; overflow-x: auto; line-height: 1.6; margin: 0 0 14px; }
.pied { background: var(--primary-900); color: var(--primary-200); padding: 28px 0; font-size: .95rem; }
.pied a { color: var(--primary-300); }
.pied p { margin: 4px 0; }
"""
