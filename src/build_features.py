import duckdb
import os
import pandas as pd

def build_features():
    print("🚀 Démarrage de la construction des features...")

    # Connexion à la BD
    if not os.path.exists("olist.duckdb"):
        raise FileNotFoundError("Le fichier olist.duckdb n'existe pas. Lance init_db.py d'abord !")
    con = duckdb.connect(database="olist.duckdb")

    # Lecture de la requête de Feature Engineering
    print("Lecture du fichier feature_engineering.sql")

    path_sql = "sql/feature_engineering.sql" 
    if not os.path.exists(path_sql):
        # Fallback si le fichier est à la racine
        if os.path.exists("feature_engineering.sql"):
            path_sql = "feature_engineering.sql"
        else:
            raise FileNotFoundError(f"Le fichier {path_sql} est introuvable !")
    with open("sql/feature_engineering.sql", "r") as f:
        feature_query = f.read()

    # Exécution de la requête de Feature Engineering et transformation en DataFrame
    print("Exécution de la requête de Feature Engineering")
    df_ml = con.execute(feature_query).df()

    print("✅ Construction des features terminée.")

    # Verification rapide des données
    print(f"Dimensions du DataFrame: {df_ml.shape} (Lignes, Colonnes)")
    print("-" * 30)
    print("Affichage des 5 premières lignes :")
    print(df_ml.head())
    print("-" * 30)

    # Vérification de la Target
    distrib_target = df_ml['target_is_late'].value_counts(normalize=True)
    print("Distribution de la Target (is_late) :")
    print(distrib_target)

    # Sauvegarde
    output_path = 'data/processed/orders_ml.csv'
    
    # Création du dossier si inexistant
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    
    df_ml.to_csv(output_path, index=False)
    print(f"Fichier sauvegardé sous : {output_path}")

    # Vérification des valeurs manquantes (NaN)
    print("Vérification des valeurs nulles par colonne :")
    print(df_ml.isna().sum())

    con.close()

if __name__ == "__main__":
    build_features()