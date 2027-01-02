"""Charte graphique de la page de l'API : identité Dylane Ndoudy, commune à ses applications et sites.

Nuit, royal, or en signature, neutres froids, Cambria et son repli libre Caladea (charte complète : dépôt
DylaneTrader/DylaneTrader, dossier ``identite/``). L'emblème est le monogramme D de la charte, embarqué
en SVG pour que la page reste un seul fichier.
"""

EMBLEME_CLAIR = "data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%2064%2064%22%20width=%2264%22%20height=%2264%22%20role=%22img%22%20aria-label=%22Dylane%20Ndoudy%22%3E%3Ctitle%3EDylane%20Ndoudy%3C/title%3E%3Cg%20transform=%22translate(0.0%200.0)%20scale(1.0)%22%3E%3Crect%20width=%2264%22%20height=%2264%22%20rx=%2214%22%20fill=%22%23003250%22/%3E%3Cpath%20d=%22M19%2015%20H30%20A17%2017%200%200%201%2030%2049%20H19%20Z%22%20fill=%22none%22%20stroke=%22%23F2F5FF%22%20stroke-width=%225.5%22%20stroke-linejoin=%22round%22/%3E%3Cpath%20d=%22M25%2041%20L31%2035%20L35.5%2038.5%20L46.5%2024%22%20fill=%22none%22%20stroke=%22%23003250%22%20stroke-width=%228.5%22%20stroke-linecap=%22round%22%20stroke-linejoin=%22round%22/%3E%3Cpath%20d=%22M25%2041%20L31%2035%20L35.5%2038.5%20L46.5%2024%22%20fill=%22none%22%20stroke=%22%237EA7F9%22%20stroke-width=%223.6%22%20stroke-linecap=%22round%22%20stroke-linejoin=%22round%22%20pathLength=%221%22/%3E%3Ccircle%20cx=%2249.2%22%20cy=%2220.6%22%20r=%223.6%22%20fill=%22%23D4A84B%22/%3E%3C/g%3E%3C/svg%3E"
EMBLEME = "data:image/svg+xml,%3Csvg%20xmlns=%22http://www.w3.org/2000/svg%22%20viewBox=%220%200%2064%2064%22%20width=%2264%22%20height=%2264%22%20role=%22img%22%20aria-label=%22Dylane%20Ndoudy%22%3E%3Ctitle%3EDylane%20Ndoudy%3C/title%3E%3Cg%20transform=%22translate(0.0%200.0)%20scale(1.0)%22%3E%3Crect%20width=%2264%22%20height=%2264%22%20rx=%2214%22%20fill=%22%23001A26%22/%3E%3Cpath%20d=%22M19%2015%20H30%20A17%2017%200%200%201%2030%2049%20H19%20Z%22%20fill=%22none%22%20stroke=%22%23F2F5FF%22%20stroke-width=%225.5%22%20stroke-linejoin=%22round%22/%3E%3Cpath%20d=%22M25%2041%20L31%2035%20L35.5%2038.5%20L46.5%2024%22%20fill=%22none%22%20stroke=%22%23001A26%22%20stroke-width=%228.5%22%20stroke-linecap=%22round%22%20stroke-linejoin=%22round%22/%3E%3Cpath%20d=%22M25%2041%20L31%2035%20L35.5%2038.5%20L46.5%2024%22%20fill=%22none%22%20stroke=%22%237EA7F9%22%20stroke-width=%223.6%22%20stroke-linecap=%22round%22%20stroke-linejoin=%22round%22%20pathLength=%221%22/%3E%3Ccircle%20cx=%2249.2%22%20cy=%2220.6%22%20r=%223.6%22%20fill=%22%23D4A84B%22/%3E%3C/g%3E%3C/svg%3E"

CSS = """
@import url("https://fonts.googleapis.com/css2?family=Caladea:ital,wght@0,400;0,700;1,400&family=JetBrains+Mono:wght@400;600&display=swap");
:root {
  --or: #D4A84B;
  --primary-100: #F2F5FF; --primary-200: #B9CCFE; --primary-300: #7EA7F9; --primary-400: #4284EB;
  --primary-500: #0C64CF; --primary-600: #0456A4; --primary-700: #01467A; --primary-800: #003250;
  --primary-900: #001A26;
  --neutral-100: #FAFAFC; --neutral-200: #E7E8ED; --neutral-700: #686D71;
  --ombre: 0 2px 4px rgba(0, 50, 80, .07), 0 6px 16px rgba(0, 50, 80, .07);
  --serif: Cambria, Caladea, Georgia, "Times New Roman", serif;
  --mono: "JetBrains Mono", ui-monospace, "SFMono-Regular", Consolas, monospace;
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
.conteneur { width: 100%; max-width: 1280px; margin: 0 auto; padding: 0 32px; }
@media (max-width: 640px) { .conteneur { padding: 0 16px; } body { font-size: 17px; } }
.barre-haut {
  position: sticky; top: 0; z-index: 10; color: #fff; background: rgba(0, 26, 38, .94);
  -webkit-backdrop-filter: blur(16px) saturate(180%); backdrop-filter: blur(16px) saturate(180%);
  border-bottom: 1px solid var(--primary-700);
}
.barre-haut .conteneur { display: flex; align-items: center; justify-content: space-between; height: 60px; gap: 16px; }
.marque { color: #fff; text-decoration: none; font-size: 1.25rem; font-weight: 700; display: flex; align-items: center; gap: 10px; }
.marque b { color: var(--or); }
.logo { display: block; width: 34px; height: 34px; flex: none; }
.barre-haut nav a { color: var(--primary-200); text-decoration: none; border: 1px solid var(--primary-700); padding: 4px 12px; border-radius: 999px; }
.barre-haut nav a:hover { color: #fff; }
.hero {
  color: #fff; padding: 56px 0 60px;
  background: radial-gradient(1000px 460px at 85% -10%, var(--primary-700) 0%, transparent 60%),
              linear-gradient(160deg, var(--primary-900) 0%, var(--primary-800) 100%);
}
.surtitre { text-transform: uppercase; letter-spacing: .12em; font-size: .78rem; color: var(--or); margin: 0 0 12px; }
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
.pied a { color: var(--or); }
.pied p { margin: 4px 0; }
"""
