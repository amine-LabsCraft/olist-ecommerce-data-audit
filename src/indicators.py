"""Calcul des indicateurs derives et scores vendeurs."""
import pandas as pd
import numpy as np


def build_indicators(df: pd.DataFrame) -> pd.DataFrame:
    """Construit toutes les colonnes derivees necessaires a l'analyse."""
    df = df.copy()

    # Financiers
    df["chiffre_affaires"] = df["price"]
    df["frais_livraison_total"] = df["freight_value"]
    df["montant_total"] = df["price"].fillna(0) + df["freight_value"].fillna(0)

    # Delais
    df["delai_livraison"] = (
        df["order_delivered_customer_date"] - df["order_purchase_timestamp"]
    ).dt.days
    df["retard_livraison"] = (
        df["order_delivered_customer_date"] - df["order_estimated_delivery_date"]
    ).dt.days
    df["est_en_retard"] = df["retard_livraison"] > 0

    # Temporels
    df["mois_achat"] = df["order_purchase_timestamp"].dt.month
    df["annee_achat"] = df["order_purchase_timestamp"].dt.year
    df["mois_annee"] = df["order_purchase_timestamp"].dt.to_period("M").astype(str)
    df["trimestre"] = df["order_purchase_timestamp"].dt.to_period("Q").astype(str)

    # Qualite
    df["note_faible"] = df["review_score"] <= 2
    df["note_elevee"] = df["review_score"] >= 4

    # Buckets delai
    df["bucket_delai"] = pd.cut(
        df["delai_livraison"],
        bins=[-0.001, 7, 14, 21, float("inf")],
        labels=["0-7j", "7-14j", "14-21j", ">21j"],
    )

    # Buckets poids
    if "product_weight_g" in df.columns:
        df["product_weight_bucket"] = pd.cut(
            df["product_weight_g"],
            bins=[-0.001, 500, 5000, float("inf")],
            labels=["leger", "moyen", "lourd"],
        )

    return df


def compute_kpis(df: pd.DataFrame) -> pd.DataFrame:
    """Retourne le tableau des KPIs principaux."""
    n_orders = df["order_id"].nunique()
    ca_total = df["price"].sum()
    panier_moyen = df.groupby("order_id")["price"].sum().mean()
    montant_moyen = df.groupby("order_id")["montant_total"].sum().mean()
    note_globale = df["review_score"].mean()
    taux_retard = df["est_en_retard"].mean() * 100
    delai_moyen = df["delai_livraison"].mean()
    taux_notes_faibles = df["note_faible"].mean() * 100
    n_sellers = df["seller_id"].nunique()
    n_categories = df["product_category_name"].nunique()

    kpis = pd.DataFrame({
        "KPI": [
            "Chiffre d'affaires total (BRL)",
            "Nombre total de commandes",
            "Panier moyen (BRL)",
            "Montant moyen total avec livraison (BRL)",
            "Note client moyenne",
            "Taux de commandes en retard (%)",
            "Delai de livraison moyen (jours)",
            "Taux de notes faibles <=2 (%)",
            "Nombre de vendeurs actifs",
            "Nombre de categories actives",
        ],
        "Valeur": [
            f"{ca_total:,.2f}",
            f"{n_orders:,}",
            f"{panier_moyen:,.2f}",
            f"{montant_moyen:,.2f}",
            f"{note_globale:.2f} / 5",
            f"{taux_retard:.1f}%",
            f"{delai_moyen:.1f}",
            f"{taux_notes_faibles:.1f}%",
            f"{n_sellers:,}",
            f"{n_categories}",
        ],
    })
    return kpis


def _normalize(series: pd.Series) -> pd.Series:
    s = series.astype(float)
    if s.max() == s.min():
        return pd.Series(0.5, index=s.index)
    return (s - s.min()) / (s.max() - s.min())


def compute_seller_scores(df: pd.DataFrame, min_orders: int = 10) -> pd.DataFrame:
    """Calcule un score composite par vendeur (>= min_orders commandes)."""
    grp = df.groupby("seller_id")
    n_orders = grp["order_id"].nunique()
    note = grp["review_score"].mean()
    taux_retard = grp["est_en_retard"].mean()
    taux_livraison_reussie = grp.apply(
        lambda x: (x["order_status"] == "delivered").mean()
    )
    ca = grp["price"].sum()

    nb_mois_actifs = grp["mois_annee"].nunique()
    nb_mois_dataset = df["mois_annee"].nunique()
    regularite = nb_mois_actifs / max(nb_mois_dataset, 1)

    scores = pd.DataFrame({
        "nb_commandes": n_orders,
        "note_moyenne": note,
        "taux_retard": taux_retard.fillna(0),
        "taux_livraison_reussie": taux_livraison_reussie.fillna(0),
        "regularite": regularite.fillna(0),
        "CA": ca,
    })
    scores = scores[scores["nb_commandes"] >= min_orders].copy()

    note_norm = _normalize(scores["note_moyenne"].fillna(scores["note_moyenne"].mean()))
    scores["score_vendeur"] = (
        0.40 * note_norm
        + 0.30 * (1 - scores["taux_retard"].clip(0, 1))
        + 0.20 * scores["taux_livraison_reussie"].clip(0, 1)
        + 0.10 * scores["regularite"].clip(0, 1)
    )
    return scores.sort_values("score_vendeur", ascending=False).reset_index()


def haversine(lat1, lon1, lat2, lon2):
    """Distance en km entre deux points GPS (formule haversine)."""
    from math import radians, sin, cos, sqrt, atan2
    if any(pd.isna(v) for v in (lat1, lon1, lat2, lon2)):
        return np.nan
    R = 6371
    dlat = radians(lat2 - lat1)
    dlon = radians(lon2 - lon1)
    a = sin(dlat / 2) ** 2 + cos(radians(lat1)) * cos(radians(lat2)) * sin(dlon / 2) ** 2
    return R * 2 * atan2(sqrt(a), sqrt(1 - a))


def haversine_vec(lat1, lon1, lat2, lon2):
    """Version vectorisee de haversine sur des arrays numpy."""
    R = 6371.0
    lat1, lon1, lat2, lon2 = map(np.radians, (lat1, lon1, lat2, lon2))
    dlat = lat2 - lat1
    dlon = lon2 - lon1
    a = np.sin(dlat / 2) ** 2 + np.cos(lat1) * np.cos(lat2) * np.sin(dlon / 2) ** 2
    return 2 * R * np.arcsin(np.sqrt(a))
