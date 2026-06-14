# Spécification de la présentation exécutive — Audit Olist E-Commerce

> **Public cible** : Comité exécutif Olist (CEO, direction logistique, direction marketplace, direction data)
> **Durée cible** : 15 minutes de présentation + 5 minutes de Q&A
> **Format** : 22 slides 16:9, palette projet, livré en `.pptx` ou Google Slides

---

## Charte graphique commune à tous les slides

- **Palette** : bleu primaire `#2563EB`, violet secondaire `#7C3AED`, vert succès `#16A34A`, orange avertissement `#D97706`, rouge danger `#DC2626`, gris neutre `#6B7280`
- **Typographie** : Segoe UI Semibold (titres) / Segoe UI (corps) / 18-22 pt minimum sur scène
- **En-tête** (uniforme) : section en haut à gauche en majuscules 10 pt couleur primaire (`02 — DATASET`, `05 — ANALYSES`, etc.)
- **Pied de page** (uniforme) : `Olist Audit · Module Traitement de Données` à gauche, `n / 22` à droite, gris neutre 9 pt
- **Texte** : maximum 6 à 8 lignes de puces par slide ; le reste est visuel
- **Insights majeurs** : carte fond `#F3F4F6`, bordure 1 pt couleur primaire, padding interne 16 pt, titre `INSIGHT` en majuscules 10 pt
- **Tableaux** : alternance de lignes (lignes paires `#F9FAFB`, impaires blanc), en-têtes fond gris foncé `#0F172A`, texte blanc gras
- **Animations** : aucune transition tape-à-l'œil ; un léger fondu (250 ms) entre slides

---

### Slide 1 : Page de titre

**Message clé.** Annoncer le sujet et le mandat : un audit data complet de la marketplace Olist, basé sur 2 ans de données réelles, pour répondre à une question stratégique.

**Contenu textuel.**
- Sur-titre : `AUDIT DATA · E-COMMERCE`
- Titre principal (XXL) : `Olist Brazilian Marketplace.`
- Sous-titre : `Comprendre. Mesurer. Recommander.`
- Bandeau de stats : `99 441 commandes · 3 095 vendeurs · 73 catégories · 27 états · 2016–2018`
- Pied : `Module Traitement de Données — Équipe Data — [date]`

**Spécifications visuelles.**
- Fond plein couleur sombre `#0F172A`. Bande verticale gauche 4 % de largeur en `#2563EB`.
- Deux cercles décoratifs en haut à droite : un grand `Ø 5 in` en `#2563EB` à 70 % d'opacité, un plus petit `Ø 3 in` en `#7C3AED` à 60 %.
- Titre en blanc 54 pt, sous-titre 22 pt en gris clair `#CBD5E1`.
- Bandeau stats encadré par une barre horizontale 6 pt en `#2563EB` au-dessus.
- Aucun logo client ; on reste sobre.

**Note pour l'orateur.** *« Bonjour. Aujourd'hui je vous présente les conclusions de notre audit complet de la marketplace Olist sur deux années de données réelles. L'objectif est simple : vous donner des décisions actionnables. »*

---

### Slide 2 : Agenda

**Message clé.** Donner la carte du voyage en six chapitres pour que le comité sache où l'on va.

**Contenu textuel.**
- 01 — Le contexte business *(la question à laquelle on répond)*
- 02 — Le dataset Olist *(9 tables, 1 M de lignes géo)*
- 03 — Pipeline de traitement *(du CSV brut à la master_table)*
- 04 — Indicateurs clés (KPI) *(11 métriques qui résument tout)*
- 05 — Analyses métier *(satisfaction, logistique, vendeurs, catégories, géo)*
- 06 — Recommandations *(10 actions, 5 KPIs mensuels)*

**Spécifications visuelles.**
- Fond blanc. Mise en grille 2 colonnes × 3 lignes de cartes uniformes (1,35 in de haut, 5,9 in de large).
- Chaque carte : numéro à gauche dans un bloc plein couleur (largeur 0,95 in), texte à droite sur fond `#F9FAFB`.
- Couleurs des numéros par carte (cycle) : `#2563EB`, `#7C3AED`, `#D97706`, `#16A34A`, `#DC2626`, `#2563EB`.
- Titre de slide en haut : barre verticale d'accent 0,08 in × 0,7 in en bleu primaire suivie du numéro `00` puis du titre `Au programme`.
- Sous-titre en gris : *« Six chapitres pour passer des données brutes aux décisions »*.

---

### Slide 3 : Contexte business et question de direction

**Message clé.** Olist est une marketplace bi-face Brésil ; la direction veut savoir où agir pour augmenter la satisfaction client. C'est la question pivot de toute la présentation.

**Contenu textuel.**
- Encart « Question de direction » (citation pleine largeur) :
  > *« Si vous étiez responsables de cette marketplace, quelles décisions prendriez-vous pour augmenter la satisfaction client et améliorer la performance globale ? »*
- Sous-section « 5 leviers stratégiques » avec 5 vignettes : Satisfaction client · Délais livraison · Performance vendeurs · Rentabilité catégories · Qualité globale.

**Spécifications visuelles.**
- Citation : encadrée pleine largeur (11,9 in × 1,6 in), fond `#2563EB`, texte blanc 20 pt en italique. Au-dessus du bloc, surtitre `QUESTION DE DIRECTION` en bleu clair `#CBDCFE` 11 pt.
- 5 vignettes en bas, alignées en grille 5 colonnes (chaque carte 2,3 in × 2 in). Fond `#F3F4F6`, barre supérieure 0,12 in en couleur thématique : `#2563EB` / `#D97706` / `#7C3AED` / `#16A34A` / `#DC2626`.
- Chaque vignette : mot-clé en 20 pt gras (ex. *Satisfaction*) puis sous-mot 14 pt gris (ex. *client*), centrés.

**Note pour l'orateur.** *« La direction nous a posé une question simple. Notre travail : la transformer en plan d'action mesurable. Cinq leviers stratégiques sont concernés. »*

---

### Slide 4 : Schéma des données (version exécutive)

**Message clé.** Montrer en 10 secondes la structure du dataset : 9 tables interconnectées, ordres au centre, volumes hétérogènes.

**Contenu textuel.**
- 4 big numbers : `99 441` commandes · `3 095` vendeurs · `96 096` clients · `113 425` lignes après jointure
- Liste des 8 tables avec volume : orders 99k, order_items 112k, customers 99k, products 33k, sellers 3k, payments 104k, reviews 99k, geolocation 1M
- Source : Kaggle / Olist (anonymisé)

**Spécifications visuelles.**
- 4 KPI en haut, ligne de tuiles 2,85 in × 1,6 in, fond `#F3F4F6`, barre verticale gauche 0,1 in en couleur (rotation des 4 couleurs).
- Bas du slide en deux colonnes :
  - Colonne gauche : grille 4×2 de pastilles tables (2,8 in × 0,45 in), barre de couleur à gauche thématique (orders/items en bleu, customers/products en violet, sellers/payments en orange, reviews/geo en vert), nom à gauche, volume aligné à droite.
  - Colonne droite : **diagramme ERD simplifié** — 6 rectangles arrondis (orders au centre, customers à gauche, sellers à droite, products en haut, payments et reviews en bas). Clés primaires en gras et soulignées. Flèches directionnelles avec cardinalités `(1,N)` ou `(1,1)`. Lignes pleines pour relations principales, pointillées pour optionnelles.
  - Logo de coin : *« source : Kaggle »* en gris 9 pt.
- Aucune table secondaire (geolocation, translations) dans l'ERD pour rester lisible.

---

### Slide 5 : Préparation et nettoyage — l'essentiel

**Message clé.** Les données sont propres, traçables et reproductibles ; aucune incohérence majeure n'a été masquée.

**Contenu textuel.**
- Pipeline en 6 étapes : *CSV brut → Audit → Nettoyage → Jointures → Indicateurs → Master table*
- Statistiques de couverture : `100 %` customer_id · `99,3 %` product_id · `99,3 %` seller_id · `100 %` payments · `99,2 %` reviews
- 3 décisions clés :
  - `geolocation` : 1 000 163 lignes brutes → 19 015 médianes par zip
  - Statuts : `delivered` uniquement pour analyses satisfaction
  - Aucune incohérence temporelle détectée (livraison ≥ achat partout)
- Mention : 12 tests pytest passants (qualité données automatisée)

**Spécifications visuelles.**
- Bandeau supérieur : 6 cartes étapes alignées en ligne, séparées par des flèches `▶` grises. Chaque carte 1,9 in × 2 in, en-tête plein couleur thématique (cycle palette), titre étape + description courte, fond carte `#F3F4F6`.
- Bandeau inférieur sombre `#0F172A` (11,9 in × 1,4 in) avec 5 mini-cartouches de couverture : grand pourcentage `100 %` en vert `#16A34A` 22 pt + label sous-titre en gris clair `#CBD5E1`.
- En haut à droite : pictogramme `✓ 12/12 tests passants` dans un badge vert.

**Note pour l'orateur.** *« On a investi du temps dans le nettoyage pour pouvoir vous montrer des chiffres fiables. Aucune incohérence temporelle, couverture des jointures supérieure à 99 %, et 12 tests automatisés vérifient en permanence la qualité de la table finale. »*

---

### Slide 6 : Tableau de bord des KPI

**Message clé.** Olist génère 13,6 M BRL sur 2 ans avec une note saine en surface (4,02/5), mais 16,3 % de notes faibles révèlent un problème sous-jacent.

**Contenu textuel.** *(Aucun texte courant — uniquement la grille de big numbers ci-dessous)*

| KPI | Valeur | Couleur d'affichage |
|---|---|---|
| Chiffre d'affaires | **13,6 M BRL** | `#2563EB` |
| Commandes | **99 441** | `#7C3AED` |
| Panier moyen | **136,68 BRL** | `#16A34A` |
| Note moyenne | **4,02 / 5** | `#D97706` |
| Taux de retard | **6,41 %** | `#DC2626` |
| Délai moyen | **12,0 j** | `#2563EB` |
| Notes ≤ 2 | **16,34 %** | `#DC2626` |
| Vendeurs actifs | **3 095** | `#7C3AED` |

**Spécifications visuelles.**
- Grille 4 × 2 de tuiles uniformes (2,95 in × 2,5 in), fond `#F3F4F6`, barre supérieure 0,07 in plein couleur thématique.
- Big number 42 pt couleur thématique, unité en 14 pt gris neutre, label en 13 pt gras gris foncé `#0F172A`.
- Espacement vertical et horizontal de 0,1 in entre les tuiles.
- Aucun graphique : c'est un tableau de bord chiffré pur, lisible en 5 secondes.

**Note pour l'orateur.** *« Trois chiffres à retenir. 13,6 millions de revenus. 4,02 sur 5 en note. Et surtout : 16,3 % de notes inférieures ou égales à 2. Le reste de la présentation explique ce dernier chiffre. »*

---

### Slide 7 : Analyse satisfaction — l'impact du retard sur la note

**Message clé.** Le retard de livraison est le levier de satisfaction n°1 : il fait chuter la note de 1,88 point en moyenne. Effet statistiquement très robuste.

**Contenu textuel.**
- Encart insight : *« Une commande en retard perd en moyenne 1,88 point sur 5. C'est l'effet le plus puissant identifié dans cet audit. »*
- 3 lignes de chiffres :
  - À l'heure : note moyenne **4,14 / 5**
  - En retard : note moyenne **2,26 / 5**
  - Test Mann-Whitney U : **p < 0,001** (significatif)

**Spécifications visuelles.**
- **Graphique gauche (6 in × 4,5 in)** : boxplot horizontal de `review_score` selon `est_en_retard`. Deux boîtes côte à côte. Boîte « À l'heure » en `#16A34A`, boîte « En retard » en `#DC2626`. Médianes mises en évidence par une barre noire 2 pt. Annotation directe sur chaque boîte avec la moyenne. Axes : x = note 1 à 5, y = catégorie. Titre du graphique : *« Note client selon le statut de livraison »*.
- **Graphique droite (6 in × 4,5 in)** : barplot `note moyenne` par bucket de délai (0–5 j, 6–10 j, 11–15 j, 16+ j). Barres en dégradé du vert au rouge. **Barres d'erreur IC 95 %** en T noir. Ligne horizontale pointillée à `note moyenne globale = 4,02`. Annotation flèche rouge sur la barre `16+ j` indiquant *« Décrochage après 14 jours »*.
- Encart insight en bas pleine largeur : fond `#F3F4F6`, bordure 1 pt `#2563EB`, contient la phrase clé.

**Note pour l'orateur.** *« Quand on creuse, on découvre que c'est presque mécanique : plus la commande met du temps, plus la note tombe. Le décrochage est franc à partir de 14 jours. »*

---

### Slide 8 : Analyse satisfaction — délai et frais de livraison

**Message clé.** Au-delà du retard, le délai brut et les frais de livraison contribuent négativement à la satisfaction, mais avec des magnitudes différentes.

**Contenu textuel.**
- Sous-titre : *« Deux variables logistiques, deux effets distincts »*
- Bloc gauche : **Délai de livraison**
  - Buckets : 0–7 j (note 4,3), 7–14 j (note 4,1), 14–21 j (note 3,8), >21 j (note 3,3)
  - Verdict : effet linéaire jusqu'à 14 j, accélération au-delà
- Bloc droit : **Frais de livraison**
  - Corrélation Spearman : ρ ≈ −0,11 (faible mais significative, p < 0,001)
  - Verdict : les frais ne sont pas le facteur dominant, mais ils contribuent
- Mini-conclusion : *« Le levier prioritaire reste le délai, pas le prix du freight. »*

**Spécifications visuelles.**
- Layout en deux colonnes égales.
- **Colonne gauche** : lineplot `note moyenne ± IC95 %` par bucket de délai. Ligne en `#2563EB`, ronds 8 pt aux points. Bandes IC en `#2563EB` à 20 % d'opacité. Annotations textuelles directement à côté de chaque point. Titre : *« Note moyenne par tranche de délai »*.
- **Colonne droite** : nuage de points `freight_value` (x, échantillon 20 000 points pour lisibilité) vs `review_score` (y, jitter ±0,15). Points alpha 0,05 en `#2563EB`. Droite de régression rouge `#DC2626` 2 pt. Annotation en haut à droite : *« Spearman ρ = −0,11 (p < 0,001) »*. Axe x limité au P99 pour éliminer les outliers.
- Bandeau insight bas : fond bleu nuit `#0F172A`, texte blanc gras 14 pt — *« Le délai écrase tout. Les frais sont un effet secondaire. »*

---

### Slide 9 : Logistique et géographie — taux de retard par état

**Message clé.** Le retard global de 6,4 % cache des écarts énormes : jusqu'à 20 % dans le Nord-Est. Les hubs SP/RJ tirent la moyenne nationale.

**Contenu textuel.**
- Big number central : *moyenne nationale `6,4 %`*
- Top 5 des pires états :
  - **AL** Alagoas — 20,0 %
  - **MA** Maranhão — 17,3 %
  - **SE** Sergipe — 15,6 %
  - **PI** Piauí — 13,1 %
  - **CE** Ceará — 13,0 %
- Insight : *« Les 5 pires sont tous au Nord-Est, à 1 500–2 500 km des hubs logistiques de São Paulo. »*

**Spécifications visuelles.**
- **Graphique gauche (7,5 in × 5 in)** : barplot horizontal du taux de retard par état (filtre ≥ 50 commandes), trié décroissant. Barres au-dessus de la moyenne nationale en `#DC2626`, en dessous en `#6B7280`. Ligne verticale rouge pointillée à `6,4 %` avec annotation *« Moyenne nationale »*. Ordre du haut vers le bas : AL, MA, SE, PI, CE, …, SP.
- **Panneau droit (4 in × 5 in)** : 5 cartouches empilées, format `[CODE 2 lettres][nom état][taux %]`. Code dans un carré rouge `#DC2626` (0,7 in × 0,55 in), texte blanc 14 pt gras ; nom à droite en 12 pt gras gris foncé ; pourcentage à droite en 14 pt gras rouge.
- Sous le panneau droit : encart `#2563EB` plein couleur (4 in × 1 in) avec sur-titre *« MOYENNE NATIONALE »* 10 pt et *« 6,4 % »* en 28 pt blanc gras.

**Note pour l'orateur.** *« On a un problème géographique. La moyenne de 6 % est rassurante mais trompeuse : dans certains états, c'est une commande sur cinq qui arrive en retard. »*

---

### Slide 10 : Logistique — distance vendeur-client et poids produit

**Message clé.** La distance et le poids sont des prédicteurs de retard : au-delà de 500 km ou 5 kg, les délais et retards explosent.

**Contenu textuel.**
- Bloc gauche : **Distance vendeur-client (haversine)**
  - 0–100 km : retard ↓ — délai moyen ~7 j
  - 100–500 km : retard moyen — délai ~12 j
  - >500 km : retard ↑↑ — délai ~16 j
- Bloc droit : **Poids produit**
  - Léger (<500 g) : délai médian ~10 j
  - Moyen (500 g–5 kg) : délai médian ~12 j
  - Lourd (>5 kg) : délai médian ~14 j
- Insight : *« La logistique inter-états sur produits lourds est le point noir opérationnel. »*

**Spécifications visuelles.**
- Layout en deux colonnes.
- **Colonne gauche** : barplot groupé à 2 séries (délai moyen + taux retard) par bucket de distance. Délai en `#2563EB`, taux retard en `#DC2626` (axe Y secondaire). Annotations directes sur chaque barre. Titre : *« Distance vs performance livraison »*.
- **Colonne droite** : boxplot vertical du `delai_livraison` par `product_weight_bucket`. Trois boîtes (vert clair → orange → rouge). Limite Y au P99 pour éviter l'écrasement. Médiane en gras dans chaque boîte.
- Encart bas pleine largeur : fond `#F3F4F6`, bordure 1 pt `#2563EB`. Texte : *« Distance et poids sont multiplicatifs : un produit lourd en inter-état cumule les deux pénalités. »*

---

### Slide 11 : Performance vendeurs — score composite et bubble chart

**Message clé.** Une bubble chart révèle visuellement les profils vendeurs ; quelques outliers à fort volume tirent la note vers le bas.

**Contenu textuel.**
- Définition du **score composite vendeur** :
  - 40 % note moyenne normalisée
  - 30 % (1 − taux de retard)
  - 20 % taux de livraison réussie
  - 10 % régularité d'activité
- Filtre : ≥ 10 commandes (3 095 vendeurs → ~750 retenus)
- 4 profils visibles : *Champions* (haut score, fort CA), *Niches qualité* (haut score, faible CA), *Volume risqué* (faible score, fort CA), *Problématiques* (faible score, faible CA)

**Spécifications visuelles.**
- **Bubble chart pleine largeur (10 in × 5 in)** :
  - Axe X : `note moyenne` du vendeur, échelle 1 à 5
  - Axe Y : `chiffre d'affaires` total, **échelle logarithmique** (10² à 10⁶)
  - Taille de bulle : `nombre de commandes` (50 à 2 000)
  - Couleur de bulle : `taux de retard`, dégradé vert `#16A34A` → jaune → rouge `#DC2626`
  - Lignes de référence : verticale pointillée à `note = 3,0` (rouge), horizontale à `CA médian` (gris)
- **Annotations directes** : flèches noires + label sur 4 vendeurs problématiques typiques (*« Volume haut, note 2,8, retard 35 % »*) et 2 champions (*« Note 4,7, 1 200 commandes »*).
- **Bande latérale droite (3 in)** : encart « Score composite » avec la formule en pseudo-LaTeX, et 4 mini-icônes pour les 4 profils, chaque profil avec un point de couleur correspondante.
- Légende couleur en bas : barre dégradée `0 % → 50 %` taux de retard.

---

### Slide 12 : Matrice de surveillance des vendeurs à risque

**Message clé.** Une trentaine de vendeurs cumulent les drapeaux rouges. Ils sont la cible immédiate d'un plan d'action.

**Contenu textuel.**
- Critères de la matrice (union — au moins un critère déclenche la surveillance) :
  - **Critère A** : note moyenne < 3,0 ET ≥ 30 commandes
  - **Critère B** : taux de retard > 30 % ET ≥ 30 commandes
  - **Critère C** : top 20 % CA ET note < 3,5 *(à fort impact)*
- Big number : `~ 30 vendeurs` à mettre sous surveillance immédiate
- Plan d'action proposé : audit en 60 jours → mise sous tutelle → suspension si non-conformité

**Spécifications visuelles.**
- Layout 60 / 40.
- **Côté gauche (60 %)** : tableau de 10 vendeurs anonymisés (ID tronqué), colonnes : `seller_id`, `nb commandes`, `note moy`, `taux retard`, `CA`, `motif`. En-tête fond sombre `#0F172A` texte blanc. Lignes alternées `#F9FAFB` / blanc. Cellules `taux retard` en rouge plein couleur si > 30 %. Cellules `note moy` en rouge si < 3.
- **Côté droit (40 %)** : 3 cartes verticales pour les 3 critères (A / B / C), chacune 4 in × 1,2 in, fond `#F3F4F6`, en-tête plein couleur `#7C3AED` 0,5 in, titre du critère en blanc, description en dessous en gris foncé.
- En bas à droite : carte sombre `#0F172A` (4 in × 1,2 in) avec *« VENDEURS À SURVEILLER »* en violet 10 pt + *« ~ 30 »* en blanc 36 pt gras.

**Note pour l'orateur.** *« On ne demande pas à votre équipe d'auditer 3 000 vendeurs. On vous donne une short-list de 30 cas critiques avec la justification chiffrée. »*

---

### Slide 13 : Produits et catégories — matrice performance (CA vs note)

**Message clé.** 4 quadrants stratégiques pour piloter le mix produit ; 5 champions concentrent 40 % du CA.

**Contenu textuel.**
- 4 quadrants nommés :
  - **Champions** *(note ≥ médiane, CA ≥ médian)* — à protéger
  - **Produits d'appel** *(note ≥ médiane, CA < médian)* — à développer
  - **À surveiller** *(note < médiane, CA ≥ médian)* — risque marque
  - **À améliorer** *(note < médiane, CA < médian)* — restructurer
- Top 5 Champions : `health_beauty`, `watches_gifts`, `bed_bath_table`, `sports_leisure`, `computers_accessories` (40 % du CA)
- Top 5 Problématiques : `office_furniture`, `fashion_male_clothing`, `security_and_services`, `home_comfort_2`, `furniture_mattress_and_upholstery` *(notes basses + retards élevés)*

**Spécifications visuelles.**
- **Bubble chart matriciel pleine largeur (9 in × 5,5 in)** :
  - Axe X : `note moyenne`, échelle 3,5 à 4,8
  - Axe Y : `CA total`, **échelle logarithmique** 10⁴ à 1,5 × 10⁶
  - Taille de bulle : `nombre de commandes`
  - Couleur de bulle : `taux de retard` (vert → rouge)
  - Lignes médianes des deux axes en gris pointillé, créant 4 quadrants
  - Étiquettes des quadrants en coin : *Champions* (haut droit, fond vert clair), *Produits d'appel* (bas droit, fond bleu clair), *À surveiller* (haut gauche, fond orange clair), *À améliorer* (bas gauche, fond rouge clair) — tous à 30 % d'opacité
  - Top 5 catégories annotées directement avec leur nom (texte 10 pt gras)
- **Encart bas gauche (3,5 in × 1,5 in)** : 2 sous-listes côte à côte titrées *« Champions »* (icône ✓ vert) et *« Problématiques »* (icône ⚠ rouge), chaque liste 5 lignes courtes.

---

### Slide 14 : Analyse géographique — flux et intra/inter-état

**Message clé.** Le marché est polarisé sur SP qui agit comme hub d'envoi national. Les commandes intra-état sont structurellement mieux notées.

**Contenu textuel.**
- 38,3 % du CA généré par les clients de São Paulo
- 73,9 % du CA concentré sur les 5 premiers états (SP, RJ, MG, RS, PR)
- Comparatif intra vs inter-état :
  - Intra-état : note ↑, retard ↓
  - Inter-état : note ↓, retard ↑
  - Test Mann-Whitney : p < 0,001 (significatif)
- Distance vendeur-client (rappel slide 10) confirme l'effet géographique

**Spécifications visuelles.**
- **Heatmap pleine largeur gauche (6,5 in × 5 in)** : tableau croisé `customer_state` (lignes, top 10) × `seller_state` (colonnes, top 10), valeur = nb commandes (log). Échelle de bleu monochrome `#2563EB` du clair au foncé. Cellule diagonale (intra-état) entourée d'un cadre noir 2 pt. Annotation chiffre dans chaque cellule.
- **Panneau droit (5 in × 5 in)** divisé en 3 sous-cartes :
  - Carte 1 (gauche, vert) — *« INTRA-ÉTAT »* + flèche `↑` + *« Note + »* en grand vert
  - Carte 2 (droite, rouge) — *« INTER-ÉTAT »* + flèche `↓` + *« Note − »* en grand rouge
  - Carte 3 sombre `#0F172A` plein largeur en bas — récap distance buckets (0–100 km / 100–500 km / >500 km) en 3 lignes courtes
- Bandeau bas pleine largeur : citation *« 38,3 % du CA vient de São Paulo. Le hub logistique national est SP. »*

---

### Slide 15 : Synthèse — les trois problèmes principaux

**Message clé.** Trois leviers principaux. Tout le reste découle.

**Contenu textuel.**
- **Problème 1 — Retards de livraison**
  - 6,4 % global, jusqu'à 20 % dans certains états
  - Effet : −1,88 point de note (Mann-Whitney p < 0,001)
- **Problème 2 — Hétérogénéité vendeurs**
  - ~30 vendeurs sortent de la matrice de surveillance
  - Concentrent une part disproportionnée des avis négatifs
- **Problème 3 — Disparités géographiques**
  - 73,9 % du CA sur 5 états ; reste mal servi
  - Inter-état ≠ intra-état (Mann-Whitney p < 0,001)

**Spécifications visuelles.**
- 3 colonnes égales, chaque colonne dédiée à un problème.
- **En-tête de colonne** plein couleur (3,9 in × 0,8 in) : `#DC2626` pour P1, `#7C3AED` pour P2, `#D97706` pour P3, texte blanc gras `PROBLÈME #1` etc.
- **Corps de colonne** sur fond `#F3F4F6` (3,9 in × 4,5 in) :
  - Gros titre du problème en 24 pt gras
  - Sous-titre *« FAIT »* + bullet chiffré
  - Sous-titre *« IMPACT »* + bullet chiffré
  - Sous-titre *« LEVIER »* + bullet d'action
- En haut au-dessus des 3 colonnes : titre slide *« Trois leviers. Trois plans d'action. »*

**Note pour l'orateur.** *« Si vous ne deviez retenir qu'une slide, c'est celle-ci. Trois problèmes, chacun avec sa preuve chiffrée et son levier d'action. »*

---

### Slide 16 : Recommandations priorisées (10 actions)

**Message clé.** 10 actions concrètes, classées par effet/coût en haute / moyenne / basse priorité.

**Contenu textuel.** Tableau ci-dessous (10 lignes).

| # | Priorité | Action |
|---|---|---|
| 1 | **Haute** | Renégocier SLA carriers sur états > P75 retard (AL, MA, SE, PI, CE) |
| 2 | **Haute** | Mettre sous surveillance les ~30 vendeurs identifiés ; plan 60 j |
| 3 | **Haute** | Recalibrer le moteur ETA `order_estimated_delivery_date` inter-états |
| 4 | **Moyenne** | Subventionner le freight des catégories à frais > P75 et note < moy. |
| 5 | **Moyenne** | Coaching nouveaux vendeurs sur 90 premiers jours |
| 6 | **Moyenne** | Mise en avant catégories *« à développer »* dans le merchandising |
| 7 | **Basse** | Standardiser packaging produits lourds |
| 8 | **Basse** | Dashboard temps réel des retards par état |
| 9 | **Basse** | Enquête qualitative sur notes 1–2 sans commentaire |
| 10 | **Basse** | Test A/B prix livraison vs note |

**Spécifications visuelles.**
- 3 colonnes (Haute / Moyenne / Basse), même hauteur.
- En-tête de chaque colonne plein couleur (4 in × 0,5 in) : `#DC2626` / `#D97706` / `#16A34A`, texte blanc gras centré majuscules.
- Chaque action dans un mini-bloc : numéro à gauche (couleur thématique 14 pt gras), titre court 11 pt gras, description 9 pt gris.
- Fond colonne `#F3F4F6`. Espacement vertical 0,15 in entre actions.
- Pas de tableau classique : c'est une grille de cartes pour la lisibilité.

---

### Slide 17 : Tableau de bord mensuel — KPIs et seuils d'alerte

**Message clé.** 5 KPIs à suivre chaque mois, avec cible et seuil d'alerte. Reporting direction mensuel + dashboard opérationnel hebdo.

**Contenu textuel.** Tableau ci-dessous.

| Indicateur | Cible | Alerte | Statut actuel |
|---|---|---|---|
| Taux de retard | `< 8 %` | `> 12 %` | 🔴 6,4 % (sous cible mais hétérogène) |
| Note moyenne | `≥ 4,2` | `< 4,0` | 🟢 4,02 (proche alerte) |
| % notes faibles | `< 10 %` | `> 15 %` | 🔴 16,3 % (au-dessus alerte) |
| Délai moyen | `< 10 j` | `> 14 j` | 🟠 12,0 j |
| Vendeurs surveillés | `< 20` | `> 40` | 🟣 ~30 |

**Spécifications visuelles.**
- Tableau pleine largeur (11,9 in × 4,2 in), 4 colonnes (Indicateur / Cible / Alerte / Statut).
- En-tête : fond `#0F172A`, texte `#2563EB` 11 pt gras majuscules, hauteur 0,6 in.
- Lignes alternées : impair `#F3F4F6`, pair blanc, hauteur 0,7 in.
- Colonnes :
  - *Indicateur* aligné gauche, gras, 14 pt
  - *Cible* centré, 14 pt couleur `#16A34A`
  - *Alerte* centré, 14 pt couleur `#DC2626`
  - *Statut* représenté par une **pastille circulaire** (`Ø 0,3 in`) plein couleur (rouge / vert / orange / violet) au centre de la cellule
- Bandeau footer pleine largeur (11,9 in × 0,6 in) en `#2563EB` : *« Reporting mensuel direction · Tableau de bord opérationnel hebdomadaire logistique »* en blanc gras centré.

**Note pour l'orateur.** *« Voici les 5 indicateurs que nous vous proposons de suivre chaque mois. Trois sont actuellement dans la zone rouge ou orange. Le but de ce plan est de les faire tous passer au vert en 6 mois. »*

---

### Slide 18 : Mémorandum stratégique (page direction)

**Message clé.** Synthèse en une page format mémo : situation, priorités, indicateurs, effets attendus.

**Contenu textuel.** Format mémo avec en-tête puis 4 paragraphes courts.

> **À** : Direction Olist · **De** : Équipe Data · **Date** : [date] · **Sujet** : Plan d'amélioration satisfaction & performance globale

> **Situation actuelle.** Audit de 99 441 commandes sur 2 ans. Note saine en surface (4,02/5) mais 16,3 % de notes faibles. Cause principale identifiée : retards de livraison (effet −1,88 point, p < 0,001). Disparités géographiques fortes (jusqu'à 20 % de retard au Nord-Est).

> **Priorités d'action.** (1) Logistique : SLA carriers + recalibrage ETA. (2) Vendeurs : surveillance des ~30 cas critiques sous 60 j. (3) Catégories : subvention freight et merchandising des produits d'appel.

> **Indicateurs de suivi.** 5 KPIs mensuels avec seuils. Reporting direction mensuel, dashboard opérationnel hebdomadaire.

> **Effets attendus à 6 mois.** Taux de retard < 8 %. Note +0,2 à +0,3 point. CA top 3 états (SP/RJ/MG, 73,9 % du CA) protégé. ROI rapide attendu dès le premier trimestre.

**Spécifications visuelles.**
- Mise en page sobre, façon mémo papier : marge 1,2 in.
- En-tête bandeau bleu primaire `#2563EB` (10 in × 0,6 in) avec les 4 champs `À / De / Date / Sujet` en blanc 11 pt.
- Corps en 4 paragraphes courts, chacun précédé d'un titre gras couleur primaire.
- Aucun graphique. Une seule page de texte structuré, lisible en 90 secondes.
- Pied de slide : citation décorative en italique gris : *« Trois leviers, mesurés, priorisés, mesurables. »*

---

### Slide 19 : Analyses bonus — RFM, ML, paiements

**Message clé.** Trois analyses complémentaires confirment et enrichissent les conclusions principales.

**Contenu textuel.**
- **Segmentation RFM** : 5 segments clients (Champions, Loyaux, À risque, Perdus, Nouveaux) — base pour programme de rétention
- **Modèle ML (Random Forest)** : prédit les notes faibles ; les variables logistiques (`delai_livraison`, `est_en_retard`, `freight_value`) dominent → confirmation empirique des recommandations
- **Paiements** : carte de crédit dominante, boleto en alternative ; effet faible sur la note (Kruskal-Wallis significatif mais magnitude limitée)

**Spécifications visuelles.**
- 3 colonnes égales (3,9 in × 5 in chacune).
- Chaque colonne :
  - En-tête plein couleur thématique : RFM en `#7C3AED`, ML en `#2563EB`, Paiements en `#16A34A` (0,5 in haut)
  - Mini-figure intégrée (3,7 in × 2,5 in) — respectivement : barplot des 5 segments / barplot d'importance des features / camembert des modes de paiement
  - 3 lignes de bullet points en dessous résumant les enseignements
- Espace blanc volontaire entre les colonnes (0,3 in) pour ne pas surcharger.

**Note pour l'orateur.** *« On a aussi exploré trois pistes complémentaires. La plus importante : notre modèle de machine learning confirme que les variables logistiques sont bien les premiers prédicteurs de l'insatisfaction. »*

---

### Slide 20 : Limites de l'analyse

**Message clé.** Transparence sur ce que les données ne permettent pas de dire.

**Contenu textuel.**
- **Période** : 2 ans seulement → décomposition saisonnière sous-dimensionnée
- **Anonymisation** : pas de variable socio-démo client → segments comportementaux uniquement
- **Causalité vs corrélation** : effet retard → note très robuste, mais d'autres facteurs cachés (qualité produit, gestion litige) non mesurables
- **Géolocalisation** : médianes par `zip_code_prefix` (5 chiffres) → précision quartier, pas adresse
- **Modèle ML** : Random Forest non tuné, validation directionnelle uniquement
- **Spécificité Brésil** : généralisation à d'autres marketplaces nécessite prudence

**Spécifications visuelles.**
- Liste structurée en 6 cartes empilées 2 colonnes × 3 lignes.
- Chaque carte 5,9 in × 1,3 in, fond `#F3F4F6`, icône warning ⚠ orange `#D97706` (0,5 in × 0,5 in) à gauche, titre 14 pt gras + description 11 pt à droite.
- Bandeau supérieur gris neutre `#6B7280` 0,4 in : *« HONNÊTETÉ INTELLECTUELLE »* en blanc 11 pt majuscules.

---

### Slide 21 : Conclusion et réponse à la direction

**Message clé.** Réponse synthétique et directe à la question de la direction. Trois priorités claires.

**Contenu textuel.**
- Sur-titre : *« Notre recommandation stratégique. »*
- 3 priorités encadrées :
  - **Priorité 1 — LOGISTIQUE** : Renégocier SLA carriers + recalibrer ETA inter-états
  - **Priorité 2 — VENDEURS** : Matrice de surveillance, plan 60 j, suspension si KO
  - **Priorité 3 — CATÉGORIES** : Subventions freight + mise en avant à développer
- 4 effets attendus chiffrés à 6 mois : Retard `< 8 %` · Note `+0,2 à +0,3` · Vendeurs KO `< 20` · CA top 3 états `préservé`

**Spécifications visuelles.**
- Fond plein sombre `#0F172A`. Bande verticale gauche 4 % en `#2563EB`.
- Sur-titre en haut à gauche : *« RÉPONSE À LA DIRECTION »* en `#2563EB` 12 pt majuscules.
- Titre principal : *« Notre recommandation stratégique. »* en blanc 36 pt gras avec retour à la ligne après *« recommandation »*.
- 3 cartes de priorité alignées en ligne, chacune 3,7 in × 2 in, fond gris foncé `#1E293B`, barre supérieure 0,1 in en couleur thématique (`#DC2626`, `#7C3AED`, `#D97706`).
- En bas, 4 mini-cartouches *Effets attendus à 6 mois* : grand chiffre 22 pt en vert `#16A34A` + label 11 pt gris.

**Note pour l'orateur.** *« Pour répondre à votre question initiale : oui, nous avons identifié les leviers. Oui, ils sont actionnables sous 6 mois. Et oui, l'effet est mesurable. »*

---

### Slide 22 : Annexes / Livrables techniques

**Message clé.** Tout le travail est tracé, reproductible et auditable. Voici comment le retrouver.

**Contenu textuel.**
- Livrables disponibles :
  - `notebooks/00_MASTER.ipynb` — notebook principal exécutable d'un seul *Run All*
  - `notebooks/01_*.ipynb` à `05_*.ipynb` — étapes détaillées
  - `data/processed/master_table.csv` — table d'analyse finale (113 425 × 37)
  - `reports/figures/` — 24 figures PNG en 300 DPI
  - `src/` — 5 modules Python documentés (data_loader, cleaning, indicators, visualizations, utils)
  - `tests/` — 12 tests pytest passants (qualité données automatisée)
  - `reports/rapport_final.tex` + `rapport_final.md` — rapport détaillé (LaTeX + Markdown)
- Stack technique : Python 3.12, pandas, numpy, scipy, scikit-learn, statsmodels, matplotlib, seaborn
- Reproduction : `pip install -r requirements.txt` + `pytest tests/ -v`

**Spécifications visuelles.**
- Layout en arborescence visuelle : icône dossier 📁 à gauche (24 pt), nom de fichier en monospace, description courte à droite en gris.
- Chaque livrable sur une ligne avec un bandeau de fond `#F9FAFB` (alternance avec blanc).
- En bas à droite : QR code (placeholder) qui pointe vers le repo Git ou le dossier partagé interne.
- Bandeau pied : *« Audit reproductible · 12/12 tests passants · Code source disponible »* en bleu primaire 11 pt gras.

**Note pour l'orateur.** *« L'ensemble du travail est versionné et reproductible. Les notebooks tournent en un Run All depuis un environnement vierge. Les tests garantissent la qualité des données. Toute mise à jour du dataset peut relancer le pipeline en 3 minutes. »*

---

## Annexe — Conseils de présentation orale

1. **Rythme** : ne dépassez pas 45 secondes par slide en moyenne. Slides 4, 6, 9, 11 et 18 méritent 1 à 1,5 min.
2. **Chiffres clés à mémoriser** : `13,6 M BRL` · `4,02/5` · `−1,88 point` · `6,4 %` · `38,3 % SP` · `~ 30 vendeurs`.
3. **Storytelling recommandé** :
   - Slides 1–6 : *« Voici le terrain. »* (pose du décor, données, KPI)
   - Slides 7–14 : *« Voici les insights. »* (analyses, preuves)
   - Slides 15–18 : *« Voici les décisions. »* (synthèse, plan, KPIs)
   - Slides 19–22 : *« Voici l'éclairage complémentaire. »* (bonus, limites, conclusion, annexes)
4. **Anticiper les questions** :
   - *« Pourquoi 6 % de retard est-il un problème si la note moyenne est à 4 ? »* → Voir slide 7 (effet −1,88 point sur les commandes en retard, et slide 17 où 16,3 % de notes ≤ 2 montrent l'érosion)
   - *« Quels carriers ? »* → Données Olist anonymisées ; recommandation = audit interne en parallèle
   - *« Combien coûte le plan ? »* → Hors scope de cet audit ; à chiffrer avec direction logistique
5. **Démo possible** : avoir le notebook `00_MASTER.ipynb` ouvert en backup pour montrer un calcul live si la direction le demande.

---

*Document généré pour servir de cahier des charges visuel à un graphiste / chargé de communication. Toutes les valeurs chiffrées proviennent directement du rapport d'audit `rapport_final.tex` et de la `master_table.csv` produite par le pipeline.*
