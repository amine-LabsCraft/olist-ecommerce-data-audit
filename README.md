<p align="center">
  <img src="docs/images/banniere.svg" alt="Deux camionnettes livrent un colis : celle qui arrive à l'heure obtient 4,14 sur 5, celle qui arrive en retard 2,26 sur 5" width="100%">
</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/badge/licence-MIT-15803d" alt="Licence MIT"></a>
  <a href="https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce"><img src="https://img.shields.io/badge/données-Olist%20sur%20Kaggle-1d4ed8" alt="Données Olist sur Kaggle"></a>
  <a href="notebooks/00_MASTER.ipynb"><img src="https://img.shields.io/badge/notebooks-6-c2261c" alt="6 notebooks Jupyter"></a>
</p>

<p align="center"><b>
  <a href="#à-vous-de-deviner">Deviner</a> &nbsp;|&nbsp;
  <a href="#la-marketplace-en-chiffres">Chiffres</a> &nbsp;|&nbsp;
  <a href="#ce-que-révèle-laudit">Résultats</a> &nbsp;|&nbsp;
  <a href="#les-décisions-à-prendre">Décisions</a> &nbsp;|&nbsp;
  <a href="#le-trajet-des-données">Données</a> &nbsp;|&nbsp;
  <a href="#démarrage-rapide">Installer</a> &nbsp;|&nbsp;
  <a href="#colis-livré">Auteur</a>
</b></p>

# Audit data d'une marketplace e-commerce

Olist relie des milliers de vendeurs brésiliens à leurs clients. Entre septembre 2016 et octobre 2018, près de 100 000 commandes y ont laissé une trace : prix, trajet, date promise, date réelle, note du client.

Ce projet remonte ces traces pour répondre à une question :

> Si nous étions responsables de cette marketplace, que changerions-nous d'abord pour satisfaire les clients et améliorer la performance ?

## À vous de deviner

Vous venez de prendre la direction d'Olist. Faites votre pari, **puis** ouvrez le colis.

<details>
<summary><b>Colis 1.</b> Combien de points séparent la note d'une livraison en retard de celle d'une livraison à l'heure ?</summary>
<br>

**1,88 point sur 5.** La note moyenne passe de 4,14 à 2,26. L'écart est statistiquement significatif (test de Mann-Whitney, p < 0,001), et c'est le résultat le plus net de l'audit.

</details>

<details>
<summary><b>Colis 2.</b> La moyenne nationale des retards est de 6,41 %. Jusqu'où monte l'État le plus touché ?</summary>
<br>

**Près de 20 %, dans l'Alagoas (AL).** Suivent le Maranhão, le Sergipe, le Piauí et le Ceará : les cinq premiers sont tous dans le Nord-Est.

<img src="reports/figures/viz_b2_retard_par_etat.png" alt="Taux de retard par État : Alagoas en tête à près de 20 %, Amazonas en dernier à 3 %, moyenne nationale à 6,41 %" width="100%">

</details>

<details>
<summary><b>Colis 3.</b> Sur 3 095 vendeurs, combien faut-il surveiller en priorité ?</summary>
<br>

**13 seulement.** Ils ont au moins 30 commandes et remplissent au moins un critère : une note sous 3, plus de 30 % de retards, ou un gros chiffre d'affaires avec une note sous 3,5. La liste est dans [`vendeurs_a_surveiller.csv`](data/processed/vendeurs_a_surveiller.csv).

</details>

## La marketplace en chiffres

| Activité | | Expérience client | |
|---|---:|---|---:|
| Chiffre d'affaires | 13,59 M BRL | Note moyenne | 4,02 / 5 |
| Commandes | 99 441 | Notes faibles (≤ 2) | 16,34 % |
| Clients uniques | 96 096 | Livraisons en retard | 6,41 % |
| Vendeurs | 3 095 | Délai moyen | 12,01 jours |
| Catégories | 73 | Panier moyen | 136,68 BRL |

<img src="reports/figures/viz_dashboard_final.png" alt="Tableau de bord de l'audit : chiffre d'affaires mensuel, retards par État, note selon le retard, catégories, distribution des notes et des délais" width="100%">

<sub>Les moyennes et les taux sont calculés par ligne de commande. Une commande sans date de livraison compte comme non en retard.</sub>

## Ce que révèle l'audit

### La proximité paie

| Trajet | Note moyenne | Retards | Délai moyen |
|---|---:|---:|---:|
| Vendeur et client dans le même État | 4,15 | 4,4 % | 7,5 jours |
| Vendeur et client dans deux États | 3,95 | 7,6 % | 14,6 jours |

C'est l'argument principal pour mettre en avant les vendeurs locaux.

### Cinq catégories portent 39,7 % du chiffre d'affaires

| Catégorie | Chiffre d'affaires |
|---|---:|
| `health_beauty` | 1,26 M BRL |
| `watches_gifts` | 1,21 M BRL |
| `bed_bath_table` | 1,04 M BRL |
| `sports_leisure` | 0,99 M BRL |
| `computers_accessories` | 0,91 M BRL |

### Chaque vendeur a un score

Le score sert à classer les vendeurs, à repérer ceux à risque et à identifier les meilleurs partenaires.

```text
score_vendeur = 0,40 × note
              + 0,30 × (1 - taux de retard)
              + 0,20 × livraisons réussies
              + 0,10 × régularité
```

<details>
<summary><b>Pour aller plus loin :</b> segmentation RFM et prédiction des mauvaises notes</summary>
<br>

**Segmentation RFM.** Les clients sont répartis en cinq groupes : Champions, Loyaux, Nouveaux, À risque et Perdus.

**Prédiction des notes faibles.** Un Random Forest cherche les commandes notées 2 ou moins. Il atteint un ROC-AUC de 0,79 et retrouve 45 % des mauvaises notes. Les variables qui pèsent le plus sont les frais de livraison, le poids du produit et le délai de livraison.

</details>

## Les décisions à prendre

| Priorité | Décision |
|---|---|
| **Haute** | Renégocier les engagements de délai avec les transporteurs |
| **Haute** | Surveiller les 13 vendeurs problématiques |
| **Haute** | Recalibrer les dates de livraison annoncées |
| Moyenne | Accompagner les nouveaux vendeurs |
| Moyenne | Réduire les frais de livraison de façon ciblée |
| Moyenne | Développer les catégories bien notées |
| Basse | Suivre les retards en temps réel |
| Basse | Mener des enquêtes qualitatives |
| Basse | Tester les frais de livraison avec des tests A/B |

Le raisonnement complet est dans le [rapport final](reports/rapport_final.md).

## Le trajet des données

```mermaid
flowchart LR
    A["9 fichiers<br/>CSV"] --> B["<b>01 et 02</b><br/>Explorer, nettoyer,<br/>joindre"]
    B --> C[("Master table<br/>113 425 lignes")]
    C --> D["<b>03 et 04</b><br/>Mesurer,<br/>analyser"]
    D --> E["<b>05</b><br/>Décider"]
```

<details>
<summary><b>Les 9 tables sources</b></summary>
<br>

| Table | Contenu |
|---|---|
| `orders` | Commandes |
| `order_items` | Produits commandés |
| `customers` | Clients |
| `sellers` | Vendeurs |
| `products` | Catalogue produits |
| `payments` | Paiements |
| `reviews` | Avis clients |
| `geolocation` | Coordonnées GPS |
| `translations` | Traduction des catégories |

</details>

<details>
<summary><b>Les contrôles qualité</b></summary>
<br>

- **Dates :** aucune livraison ni approbation avant l'achat, aucune date estimée manquante sur les commandes livrées.
- **Doublons :** la table géographique passe de 1 000 163 à 19 015 lignes après agrégation.
- **Valeurs manquantes :** les catégories inconnues sont traitées, les absences qui ont un sens métier sont conservées.
- **Couverture après jointure :** clients 100 %, produits et vendeurs 99,3 %, avis 99,2 %.

</details>

<details>
<summary><b>L'organisation du dépôt</b></summary>
<br>

```text
olist-ecommerce-data-audit/
├── data/
│   ├── raw/                 9 fichiers CSV d'origine
│   └── processed/           master table et vendeurs à surveiller
├── notebooks/
│   ├── 00_MASTER.ipynb      tout le projet en une exécution
│   └── 01 à 05              une étape par notebook
├── src/                     chargement, nettoyage, indicateurs, graphiques
├── reports/                 rapport, présentation et 30 figures
├── tests/                   12 tests automatisés
├── config.py                chemins et paramètres
└── requirements.txt
```

</details>

## Démarrage rapide

Les données sont incluses : prévoyez environ 270 Mo.

```powershell
git clone https://github.com/amine-LabsCraft/olist-ecommerce-data-audit.git
cd olist-ecommerce-data-audit
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

> [!IMPORTANT]
> Les chemins sont écrits en dur. Avant de lancer le projet, remplacez `BASE_DIR` par le dossier du dépôt dans `config.py` et dans la première cellule de code de chaque notebook.

Lancez ensuite l'analyse complète, ou les notebooks 01 à 05 dans l'ordre :

```powershell
jupyter notebook notebooks/00_MASTER.ipynb
```

Les tests vérifient les jointures, la cohérence des données et les indicateurs :

```powershell
pytest tests/ -v --tb=short
```

## Colis livré

Celui-ci est arrivé à l'heure. Il contient tout le projet, et ses étiquettes mènent à la suite.

<p align="center">
  <a href="https://amine-aitali-5752.netlify.app/"><img src="docs/images/bordereau.svg" alt="Bordereau de livraison. Expéditeur : Amine Ait Ali. Destinataire : vous. Contenu : 1 audit, 6 notebooks, 30 figures. Statut : livré. Un QR code ouvre le portfolio." width="100%"></a>
</p>

<p align="center">
  <a href="https://amine-aitali-5752.netlify.app/"><img src="docs/images/etiquette_portfolio.svg" alt="Portfolio : mes études de cas" width="265"></a>
  <a href="https://github.com/amine-LabsCraft"><img src="docs/images/etiquette_github.svg" alt="GitHub : mes autres dépôts" width="265"></a>
  <a href="LICENSE"><img src="docs/images/etiquette_licence.svg" alt="Licence MIT : code réutilisable" width="265"></a>
</p>

**Un défaut dans le colis ?** [Ouvrez une issue](https://github.com/amine-LabsCraft/olist-ecommerce-data-audit/issues), le retour est gratuit.

<p align="center"><sub>
  Conçu par <a href="https://github.com/amine-LabsCraft">Amine Ait Ali</a> (<a href="https://amine-aitali-5752.netlify.app/">portfolio</a>) pour le module Traitement de Données, année 2025-2026.<br>
  Code sous <a href="LICENSE">licence MIT</a>. Données Olist sous <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/deed.fr">CC BY-NC-SA 4.0</a>.
</sub></p>
