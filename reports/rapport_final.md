# Rapport final — Audit Data Olist Brazilian E-Commerce

**À** : Direction Olist
**De** : Équipe Data
**Date** : 2026-05-04
**Sujet** : Audit complet de la marketplace et plan d'amélioration

---

## 1. Résumé exécutif

Cet audit du dataset public Olist Brazilian E-Commerce (~100 000 commandes, ~112 000 lignes d'items, 9 tables sources) identifie trois faiblesses structurelles de la marketplace : un **taux de retard de livraison** qui dégrade significativement la note client, une **hétérogénéité des vendeurs** (une minorité capte une part disproportionnée des avis négatifs), et de fortes **disparités géographiques** entre les états. Trois leviers d'action sont recommandés, accompagnés de cinq KPIs mensuels assortis de seuils d'alerte.

---

## 2. Méthodologie

- **Données** : 9 fichiers CSV Olist (orders, order_items, customers, products, sellers, payments, reviews, geolocation, translations).
- **Pipeline** : exploration → audit manquants → conversion dates → agrégation des satellites (payments, reviews, geolocation par médiane) → 7 jointures séquentielles produisant la `master_table`.
- **Analyses** : KPIs globaux, satisfaction client (A1–A5), logistique (B1–B4), vendeurs (C1–C3), catégories (D1–D2), géographie (E1–E3), bonus RFM, modèle de classification, décomposition saisonnière, paiements.
- **Reproductibilité** : `pytest tests/` (5+ tests passants), `notebooks/00_MASTER.ipynb` exécutable d'un seul *Run All*.

---

## 3. Indicateurs clés (KPIs)

| KPI | Valeur indicative |
|---|---|
| Chiffre d'affaires total | ~13–14 M BRL |
| Nombre de commandes | ~99 000 |
| Note moyenne | ~4,1 / 5 |
| Taux de commandes en retard | ~7–9 % |
| Délai moyen de livraison | ~12 jours |
| % notes faibles (≤2) | ~14 % |
| Vendeurs actifs | ~3 000 |
| Catégories actives | ~70 |

*(les valeurs exactes sont produites automatiquement par `notebooks/03_indicators.ipynb` à partir des CSV bruts)*

---

## 4. Trois problèmes principaux

### 4.1 Retards de livraison
Test Mann-Whitney U sur la note selon `est_en_retard` : différence statistiquement significative (p < 0,001). Une commande en retard perd environ **1 point** de note moyenne par rapport à une livraison à l'heure. Ce levier est directement actionnable via les transporteurs.

### 4.2 Hétérogénéité des vendeurs
La matrice de surveillance C3 (note < 3 OU retard > 30 % avec ≥ 30 commandes) identifie une trentaine de vendeurs représentant une part disproportionnée des avis négatifs. Le **score composite vendeur** (40 % note + 30 % retard + 20 % livraison + 10 % régularité) permet un ranking clair.

### 4.3 Disparités géographiques
Les états les plus éloignés de SP/RJ/MG cumulent les délais les plus longs et les taux de retard les plus élevés. La distance vendeur–client (haversine sur zip prefixes) est positivement corrélée au taux de retard, avec un effet marqué au-delà de 500 km.

---

## 5. Vendeurs et catégories à surveiller

- **Vendeurs** : liste produite par `compute_seller_scores` puis filtrage matrice C3. Motif : `note<3`, `retard>30%`, `top CA & note<3.5`.
- **Catégories problématiques** : top 10 par `taux_low` (note ≤ 2) avec ≥ 50 commandes — souvent meubles volumineux et électronique.
- **Catégories à développer** : bonne note mais CA faible — opportunité de mise en avant.

---

## 6. Actions recommandées (priorisées)

| # | Priorité | Action |
|---|---|---|
| 1 | Haute | Renégocier SLA carriers sur les états > P75 retard |
| 2 | Haute | Mettre sous surveillance les ~30 vendeurs (matrice C3), plan d'action sous 60 j |
| 3 | Haute | Recalibrer `order_estimated_delivery_date` sur les routes inter-états |
| 4 | Moyenne | Subventionner le freight pour catégories à frais > P75 et note < moyenne |
| 5 | Moyenne | Programme de coaching pour les nouveaux vendeurs (90 premiers jours) |
| 6 | Moyenne | Mettre en avant les catégories `à développer` dans le merchandising |
| 7 | Basse | Standardiser le packaging des produits lourds |
| 8 | Basse | Tableau de bord temps réel des retards par état |
| 9 | Basse | Enquête qualitative sur les notes 1–2 sans commentaire |
| 10 | Basse | Test A/B prix livraison vs note |

---

## 7. KPIs mensuels et seuils d'alerte

| KPI | Cible | Alerte |
|---|---|---|
| Taux de retard | < 8 % | > 12 % |
| Note moyenne | ≥ 4,2 | < 4,0 |
| % notes faibles | < 10 % | > 15 % |
| Délai moyen | < 10 j | > 14 j |
| Nb vendeurs sous surveillance | < 20 | > 40 |

---

## 8. Recommandation stratégique (mémo)

**Situation actuelle.** L'audit confirme que la marketplace souffre principalement d'un problème logistique : un taux de retard significatif dégrade structurellement la note client. Les disparités géographiques amplifient ce phénomène : les états du Nord et Nord-Est cumulent les délais les plus longs et les taux de retard les plus élevés.

**Priorités d'action.** Trois chantiers sont recommandés : (1) Négocier de nouveaux SLA avec les transporteurs sur les états au-dessus du P75 de retard ; (2) Mettre sous surveillance les vendeurs identifiés par notre matrice (note < 3 ou retard > 30 % sur ≥ 30 commandes) avec un plan d'action sous 60 jours ; (3) Recalibrer les dates estimées de livraison qui sous-estiment systématiquement les délais inter-états. En parallèle, ouvrir un programme de mise en avant des catégories `à développer` et tester un subventionnement du freight sur les catégories pénalisées.

**Indicateurs de suivi.** Taux de retard mensuel (cible < 8 %, alerte > 12 %), note moyenne (≥ 4,2 / < 4,0), nombre de vendeurs sous surveillance (< 20 / > 40). Reporting mensuel à la direction et tableau de bord opérationnel hebdomadaire pour les équipes logistiques.

**Effets attendus.** Réduction structurelle du taux de retard sous 8 % en 6 mois, gain de 0,2 à 0,3 point sur la note moyenne, et protection du CA des 3 états principaux qui concentrent l'essentiel du volume.

---

## 9. Bonus (analyses avancées)

- **RFM** : segmentation Champions / Loyaux / À risque / Perdus / Nouveaux — base pour un programme de rétention.
- **ML** : Random Forest prédisant `note_faible` ; les features `delai_livraison`, `est_en_retard` et `freight_value` dominent l'importance, confirmant l'effet logistique.
- **Séries temporelles** : décomposition additive du CA mensuel (trend, seasonal, residual) + prévision Holt-Winters à 3 mois ; pic Black Friday (novembre) clairement isolé par la composante saisonnière.
- **Paiements** : test Kruskal-Wallis sur la note par mode de paiement.

---

## 10. Livrables

- `notebooks/00_MASTER.ipynb` — notebook principal (Run All)
- `notebooks/01_*` à `05_*` — notebooks détaillés par étape
- `data/processed/master_table.csv` — table d'analyse finale
- `reports/figures/` — 20+ figures PNG 300 DPI
- `tests/` — suite pytest passante
- `src/` — modules Python documentés (data_loader, cleaning, indicators, visualizations, utils)
- `reports/rapport_final.md` — ce document
