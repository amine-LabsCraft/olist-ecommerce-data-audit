<p align="center">
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="docs/images/hero-mobile-sombre.svg">
  <source media="(max-width: 600px)" srcset="docs/images/hero-mobile-clair.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/hero-sombre.svg">
  <img src="docs/images/hero-clair.svg" alt="Un colis en retard perd presque deux étoiles. Audit data d&#x27;Olist, une marketplace brésilienne : 99 441 commandes, 3 095 vendeurs, 27 États, note moyenne de 4,02 sur 5." width="100%">
</picture>
</p>

<p align="center">
  <a href="#le-retard-coûte-cher"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/images/btn-resultats-sombre.svg"><img src="docs/images/btn-resultats-clair.svg" alt="Voir les résultats" height="46"></picture></a>
  <a href="#lancer-le-projet"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/images/btn-lancer-sombre.svg"><img src="docs/images/btn-lancer-clair.svg" alt="Lancer le projet" height="46"></picture></a>
  <a href="reports/rapport_final.md"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/images/btn-rapport-sombre.svg"><img src="docs/images/btn-rapport-clair.svg" alt="Lire le rapport" height="46"></picture></a>
  <a href="https://amine-aitali-5752.netlify.app/"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/images/btn-portfolio-sombre.svg"><img src="docs/images/btn-portfolio-clair.svg" alt="Voir mon portfolio" height="46"></picture></a>
</p>

# Audit data d'une marketplace e-commerce

Olist relie des milliers de vendeurs brésiliens à leurs clients. Entre septembre 2016 et octobre 2018, près de 100 000 commandes y ont laissé une trace : prix, trajet, date promise, date réelle, note du client. Ce projet suit ces traces, de la donnée brute à la décision, pour répondre à une question :

> **Si nous dirigions cette marketplace, que changerions-nous d'abord ?**

## Le retard coûte cher

Olist annonce une date de livraison à chaque client. Tant que le colis arrive avant, la note reste stable, autour de 4,2. Dès que la date est dépassée, elle s'effondre.

<p align="center">
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="docs/images/falaise-mobile-sombre.svg">
  <source media="(max-width: 600px)" srcset="docs/images/falaise-mobile-clair.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/falaise-sombre.svg">
  <img src="docs/images/falaise-clair.svg" alt="Note moyenne selon le retard : 4,2 avant la date promise, 4,0 le jour même, 2,6 à trois jours de retard, 1,7 après une semaine." width="100%">
</picture>
</p>

En moyenne, une livraison à l'heure obtient **4,14** et une livraison en retard **2,26**. L'écart de **1,88 point** est statistiquement significatif (test de Mann-Whitney, p < 0,001).

<details>
<summary><b>Voir les chiffres de la courbe</b></summary>
<br>

| Livraison par rapport à la date promise | Note moyenne |
|---|---:|
| **De 25 jours à 1 jour avant** | **4,22** |
| 7 jours avant | 4,20 |
| 3 jours avant | 4,01 |
| Le jour promis | 3,99 |
| 1 jour après | 3,68 |
| 2 jours après | 3,15 |
| 3 jours après | 2,58 |
| 5 jours après | 2,14 |
| 7 jours après | 1,89 |
| 10 jours après | 1,56 |
| **De 7 à 25 jours après** | **1,71** |

<sub>Calcul fait pour ce README à partir de la master table, sur les lignes de commande livrées et notées, avec l'écart en jours calendaires. Il ne figure pas dans les notebooks.</sub>

</details>

## La carte des retards

Un client de l'Alagoas est livré en retard près de cinq fois plus souvent qu'un client de São Paulo.

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/carte-sombre.svg">
  <img src="docs/images/carte-clair.svg" alt="Carte du Brésil : part des livraisons en retard par État. En tête, Alagoas 20,0 %, Maranhão 17,3 %, Sergipe 15,6 %, Piauí 13,1 % et Ceará 13,0 %. Moyenne du pays : 6,4 %." width="100%">
</picture>
</p>

<details>
<summary><b>Voir les 27 États</b></summary>
<br>

| État | Retards | État | Retards | État | Retards |
|---|---:|---|---:|---|---:|
| Alagoas (AL) | 20,0 % | Paraíba (PB) | 10,4 % | Distrito Federal (DF) | 5,8 % |
| Maranhão (MA) | 17,3 % | Roraima (RR) | 9,6 % | Rio Grande do Sul (RS) | 5,7 % |
| Sergipe (SE) | 15,6 % | Tocantins (TO) | 9,5 % | Minas Gerais (MG) | 4,3 % |
| Piauí (PI) | 13,1 % | Mato Grosso do Sul (MS) | 8,8 % | São Paulo (SP) | 4,3 % |
| Ceará (CE) | 13,0 % | Rio Grande do Norte (RN) | 8,8 % | Rondônia (RO) | 3,9 % |
| Bahia (BA) | 11,5 % | Pernambuco (PE) | 8,8 % | Paraná (PR) | 3,8 % |
| Rio de Janeiro (RJ) | 11,2 % | Santa Catarina (SC) | 8,0 % | Amapá (AP) | 3,7 % |
| Pará (PA) | 11,0 % | Goiás (GO) | 6,1 % | Acre (AC) | 3,3 % |
| Espírito Santo (ES) | 10,6 % | Mato Grosso (MT) | 5,9 % | Amazonas (AM) | 3,0 % |

</details>

## Treize vendeurs à suivre de près

Inutile de contrôler tout le monde. En croisant la note, les retards et le chiffre d'affaires, la liste se réduit à 13 vendeurs.

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/vendeurs-sombre.svg">
  <img src="docs/images/vendeurs-clair.svg" alt="13 vendeurs à surveiller sur 3 095 : 7 ont une note sous 3, 1 dépasse 30 % de retards, 7 ont de grosses ventes et une note sous 3,5. Deux vendeurs cumulent deux critères." width="100%">
</picture>
</p>

La liste complète est dans [`vendeurs_a_surveiller.csv`](data/processed/vendeurs_a_surveiller.csv).

<details>
<summary><b>Comment chaque vendeur est noté</b></summary>
<br>

```text
score_vendeur = 0,40 × note
              + 0,30 × (1 - taux de retard)
              + 0,20 × livraisons réussies
              + 0,10 × régularité
```

Le score classe les vendeurs, repère ceux à risque et fait ressortir les meilleurs partenaires. Dans le visuel, « grosses ventes » désigne les 20 % de vendeurs au plus gros chiffre d'affaires, parmi ceux qui ont au moins 30 commandes.

</details>

## La proximité paie

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/proximite-sombre.svg">
  <img src="docs/images/proximite-clair.svg" alt="Vendeur et client dans le même État : 7,5 jours et 4,4 % de retards. Dans deux États différents : 14,6 jours et 7,6 % de retards." width="100%">
</picture>
</p>

La note suit : **4,15** quand vendeur et client sont dans le même État, **3,95** sinon. C'est l'argument principal pour mettre en avant les vendeurs locaux.

## Ce qui se vend

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/categories-sombre.svg">
  <img src="docs/images/categories-clair.svg" alt="Chiffre d&#x27;affaires en millions de réaux : beauté et santé 1,26 ; montres et cadeaux 1,21 ; linge de maison 1,04 ; sport et loisirs 0,99 ; accessoires informatiques 0,91." width="100%">
</picture>
</p>

Ces cinq catégories, sur 73, pèsent **39,7 %** d'un chiffre d'affaires total de **13,59 millions de réaux** (BRL).

<details>
<summary><b>Voir tous les indicateurs et le tableau de bord</b></summary>
<br>

| Activité | | Expérience client | |
|---|---:|---|---:|
| Chiffre d'affaires | 13,59 M BRL | Note moyenne | 4,02 / 5 |
| Commandes | 99 441 | Notes faibles (≤ 2) | 16,34 % |
| Clients uniques | 96 096 | Livraisons en retard | 6,41 % |
| Vendeurs | 3 095 | Délai moyen | 12,01 jours |
| Catégories | 73 | Panier moyen | 136,68 BRL |

<img src="reports/figures/viz_dashboard_final.png" alt="Tableau de bord produit par les notebooks : chiffre d'affaires mensuel, retards par État, note selon le retard, catégories, distribution des notes et des délais" width="100%">

<sub>Les moyennes et les taux sont calculés par ligne de commande. Une commande sans date de livraison compte comme non en retard.</sub>

</details>

## Que faire, et dans quel ordre

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/decisions-sombre.svg">
  <img src="docs/images/decisions-clair.svg" alt="À faire d&#x27;abord : renégocier les délais avec les transporteurs, surveiller les 13 vendeurs à risque, annoncer des dates de livraison réalistes. Ensuite : accompagner les nouveaux vendeurs, réduire certains frais de livraison, mettre en avant les catégories bien notées. Plus tard : suivre les retards en temps réel, interroger les clients mécontents, tester les frais de livraison." width="100%">
</picture>
</p>

Le raisonnement complet est dans le [rapport final](reports/rapport_final.md).

## Le trajet des données

<p align="center">
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/trajet-sombre.svg">
  <img src="docs/images/trajet-clair.svg" alt="Collecter 9 tables, nettoyer, joindre en une table de 113 425 lignes, analyser en 30 figures, décider 9 actions." width="100%">
</picture>
</p>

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
<summary><b>La segmentation des clients et le modèle prédictif</b></summary>
<br>

**Segmentation RFM.** Les clients sont répartis en cinq groupes : Champions, Loyaux, Nouveaux, À risque et Perdus.

**Prédiction des notes faibles.** Un Random Forest cherche les commandes notées 2 ou moins. Il atteint un ROC-AUC de 0,79 et retrouve 45 % des mauvaises notes. Les variables qui pèsent le plus sont les frais de livraison, le poids du produit et le délai de livraison.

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

## Lancer le projet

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

## L'auteur

<p align="center">
<a href="https://amine-aitali-5752.netlify.app/">
<picture>
  <source media="(max-width: 600px) and (prefers-color-scheme: dark)" srcset="docs/images/signature-mobile-sombre.svg">
  <source media="(max-width: 600px)" srcset="docs/images/signature-mobile-clair.svg">
  <source media="(prefers-color-scheme: dark)" srcset="docs/images/signature-sombre.svg">
  <img src="docs/images/signature-clair.svg" alt="Colis livré. Amine AIT ALI, Data &amp; AI Engineer, élève-ingénieur à l&#x27;ENSA Khouribga. Casablanca, Maroc." width="100%">
</picture>
</a>
</p>

<p align="center">
  <a href="https://amine-aitali-5752.netlify.app/"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/images/btn-portfolio-sombre.svg"><img src="docs/images/btn-portfolio-clair.svg" alt="Voir mon portfolio" height="46"></picture></a>
  <a href="https://github.com/amine-LabsCraft"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/images/btn-github-sombre.svg"><img src="docs/images/btn-github-clair.svg" alt="Mes autres projets sur GitHub" height="46"></picture></a>
  <a href="LICENSE"><picture><source media="(prefers-color-scheme: dark)" srcset="docs/images/btn-licence-sombre.svg"><img src="docs/images/btn-licence-clair.svg" alt="Licence MIT" height="46"></picture></a>
</p>

<p align="center"><sub>
  Projet du module Traitement de Données, année 2025-2026. Une erreur, une idée ? <a href="https://github.com/amine-LabsCraft/olist-ecommerce-data-audit/issues">Ouvrez une issue</a>.<br>
  Code sous <a href="LICENSE">licence MIT</a>. Données <a href="https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce">Olist</a> sous <a href="https://creativecommons.org/licenses/by-nc-sa/4.0/deed.fr">CC BY-NC-SA 4.0</a>. Contours des États : IBGE.
</sub></p>
