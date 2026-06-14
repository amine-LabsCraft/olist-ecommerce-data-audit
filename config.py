"""Configuration centrale du projet — chemins, fichiers, constantes, palette."""
import os
from pathlib import Path

BASE_DIR = Path("C:/Users/amine/OneDrive/Documents/Projet_traitment_data")
RAW_DATA = BASE_DIR / "data" / "raw"
PROCESSED_DATA = BASE_DIR / "data" / "processed"
FIGURES_DIR = BASE_DIR / "reports" / "figures"

for d in (RAW_DATA, PROCESSED_DATA, FIGURES_DIR):
    d.mkdir(parents=True, exist_ok=True)

FILES = {
    "orders":       "olist_orders_dataset.csv",
    "customers":    "olist_customers_dataset.csv",
    "order_items":  "olist_order_items_dataset.csv",
    "products":     "olist_products_dataset.csv",
    "sellers":      "olist_sellers_dataset.csv",
    "payments":     "olist_order_payments_dataset.csv",
    "reviews":      "olist_order_reviews_dataset.csv",
    "geolocation":  "olist_geolocation_dataset.csv",
    "translations": "product_category_name_translation.csv",
}

STATUTS_LIVRAISON = ["delivered"]
STATUTS_EXCLUS_SATISFACTION = ["canceled", "unavailable"]
MIN_COMMANDES_VENDEUR = 10
MIN_COMMANDES_VENDEUR_STATS = 30
MIN_COMMANDES_ETAT = 50
RANDOM_STATE = 42

PALETTE = {
    "primary":   "#2563EB",
    "secondary": "#7C3AED",
    "success":   "#16A34A",
    "warning":   "#D97706",
    "danger":    "#DC2626",
    "neutral":   "#6B7280",
}
