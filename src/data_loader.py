"""Chargement des fichiers CSV bruts du dataset Olist."""
from pathlib import Path
import pandas as pd


def load_all_tables(raw_path: Path, files_dict: dict) -> dict:
    """Charge tous les CSV Olist depuis raw_path.

    Args:
        raw_path: dossier contenant les CSV bruts.
        files_dict: mapping {nom_logique: nom_fichier}.

    Returns:
        Dictionnaire {nom_logique: DataFrame}.
    """
    tables = {}
    for name, fname in files_dict.items():
        path = raw_path / fname
        if not path.exists():
            print(f"[MANQUANT] {name}: {fname}")
            continue
        tables[name] = pd.read_csv(path)
        print(f"[OK] {name} charge : {tables[name].shape}")
    return tables


def check_files(raw_path: Path, files_dict: dict) -> bool:
    """Verifie la presence de tous les CSV. Retourne True si tout est present."""
    print("=== Verification des fichiers CSV ===")
    all_ok = True
    for name, fname in files_dict.items():
        path = raw_path / fname
        status = "OK" if path.exists() else "MANQUANT"
        if status == "MANQUANT":
            all_ok = False
        print(f"[{status}] {name}: {fname}")
    if not all_ok:
        print("\nTelecharger le dataset sur "
              "https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce "
              "et placer les CSV dans data/raw/")
    return all_ok
