# Compilation du rapport LaTeX

Le rapport detaille est dans `rapport_final.tex` (~700 lignes, ~15 pages compile).

## Option 1 — MiKTeX (Windows, recommande)

1. Telecharger et installer **MiKTeX** : <https://miktex.org/download>
2. Ouvrir un terminal dans le dossier `reports/` puis :

```bat
build_pdf.bat
```

Au premier lancement, MiKTeX telechargera automatiquement les paquets manquants
(`tcolorbox`, `tabularx`, `siunitx`, `babel-french`, etc.). Compter 1–2 minutes.
Le PDF sera genere a `reports/rapport_final.pdf`.

## Option 2 — Overleaf (en ligne, sans installation)

1. Creer un compte gratuit sur <https://www.overleaf.com>
2. New Project → Upload Project → glisser-deposer **le dossier `reports/` complet**
   (le `.tex` + le sous-dossier `figures/`).
3. Cliquer sur "Recompile". Le PDF s'affiche a droite.

## Option 3 — TeXLive ou tectonic (multi-OS)

```bash
# tectonic compile + telecharge les paquets a la demande
tectonic rapport_final.tex
```

## Structure du document

- **Page de garde** avec metadonnees et objectif general
- **Sommaire** automatique (cliquable)
- **8 sections** : Introduction, Schema des donnees, Preparation, KPI, Analyses metier
  (A satisfaction, B logistique, C vendeurs, D categories, E geographie),
  Synthese 3 problemes, Recommandations, Memo strategique, Bonus, Limites, Conclusion
- **24 figures** integrees depuis `figures/` (300 DPI)
- **9 tableaux** structures (KPIs, top categories, top etats, recommandations, etc.)
- **Boites stylisees** (insightbox, warnbox, successbox) pour les messages cles
- **Palette projet** coherente avec les figures (primary #2563EB, danger #DC2626, ...)

## Si une erreur de compilation apparait

Les paquets requis sont listes en haut de `rapport_final.tex`. Avec MiKTeX, accepter
les telechargements automatiques. Si un paquet specifique manque (ex. `siunitx`),
ouvrir **MiKTeX Console → Packages** et installer manuellement.
