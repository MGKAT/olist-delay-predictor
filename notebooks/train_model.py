# /// script
# [tool.marimo.runtime]
# auto_instantiate = false
# ///

import marimo

__generated_with = "0.18.4"
app = marimo.App(width="medium")


@app.cell
def _():
    import marimo as mo
    import pandas as pd
    import numpy as np
    from sklearn.model_selection import train_test_split
    from sklearn.linear_model import LogisticRegression
    from sklearn.metrics import accuracy_score, precision_score, recall_score, f1_score, confusion_matrix
    import matplotlib.pyplot as plt

    return (
        LogisticRegression,
        accuracy_score,
        confusion_matrix,
        f1_score,
        mo,
        np,
        pd,
        plt,
        precision_score,
        recall_score,
        train_test_split,
    )


@app.cell
def _(mo):
    mo.md("""
    # Train a Linear Regression Model

    This notebook demonstrates how to train a logistic regression model using a olist_ml  dataset. You can upload your own CSV file or use the provided example dataset.
    """)
    return


@app.cell
def _(mo):
    # File upload UI for user dataset
    file_upload = mo.ui.file(label="Upload CSV file")
    file_upload
    return (file_upload,)


@app.cell
def _(file_upload, pd):
    # Load dataset: use uploaded file if available, else use example
    if file_upload.value is not None and len(file_upload.value) > 0:
        df = pd.read_csv(file_upload.value[0]['content'])
    else:
        df = pd.read_csv('C:/Users/klein/Documents/Olist_E_ Com/data/processed/orders_clean.csv')
    df.head()
    return (df,)


@app.cell
def _(df):
    # Vérfiication du type de la colonne  order_purchase_copy
    df["order_purchase_copy"].dtype
    return


@app.cell
def _(df):
    df_sorted = df.sort_values(by="order_purchase_copy", ascending=True)
    df_sorted.head()
    return (df_sorted,)


@app.cell
def _(df, mo, np):
    # UI to select features and target
    columns = df.select_dtypes(include=[np.number]).columns.tolist()
    feature_selector = mo.ui.dropdown(options=columns, label="Feature (X)")
    target_selector = mo.ui.dropdown(options=columns, label="Target (y)")
    mo.hstack([feature_selector, target_selector])
    return


@app.cell
def _(
    LogisticRegression,
    accuracy_score,
    confusion_matrix,
    df_sorted,
    f1_score,
    mo,
    precision_score,
    recall_score,
    train_test_split,
):
    # Préparation des donnée 
    y = df_sorted.target_is_late
    df_feature = ['approval_delay', 'n_items', 'total_price', 'total_freight', 'n_sellers', 'total_payment_value', 'max_installments', 'n_payment_methods']
    X =df_sorted[ df_feature]

    # Séparation des données target et features
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, shuffle=False)

    # Entrainement du modèle
    model = LogisticRegression(random_state=42, class_weight='balanced', max_iter=1000)
    model.fit(X_train, y_train)

    # Prediction
    y_pred = model.predict(X_test)

    # Metrics
    accuracy = accuracy_score(y_test, y_pred)
    precision =precision_score(y_test, y_pred)
    recall = recall_score(y_test, y_pred)
    f1 = f1_score(y_test, y_pred)
    conf_matrix = confusion_matrix(y_test, y_pred)

    mo.md(f"""
    **Résultats du Modèle (Logistic Regression)**

    - Accuracy: {accuracy:.2%}
    - Precision: {precision:.2%}
    - Recall: {recall:.2%}
    - f1 Score: {f1:.2%}

    **Matrice de Confusion :**
    {conf_matrix}
    *(Ligne 0 = À l'heure, Ligne 1 = En retard)*
    """)
    return X_test, X_train, model, y_test, y_train


@app.cell
def _(X_test, model, plt, y_test):
    from sklearn.metrics import ConfusionMatrixDisplay

    # Création de la figure
    fig, ax = plt.subplots(figsize=(8, 6))

    # Affichage de la matrice
    # On utilise le modèle et les données de test pour générer le graphique auto
    disp = ConfusionMatrixDisplay.from_estimator(
        model, 
        X_test, 
        y_test, 
        display_labels=["À l'heure (0)", "En retard (1)"], # Noms
        cmap=plt.cm.Blues, # Couleur bleu 
        normalize=None, # Mettre si vouloir en pourcentage
        ax=ax
    )

    ax.set_title("Matrice de Confusion : Réalité vs Prédiction")
    plt.gca() 
    return


@app.cell
def _(model):
    import joblib
    import os

    # Création du dossier 'models' s'il n'existe pas
    os.makedirs('models', exist_ok=True)

    # On sauvegarde le modèle
    joblib.dump(model, 'models/olist_model.pkl')

    print("Modèle sauvegardé dans 'models/olist_model.pkl'")
    return


@app.cell
def _(
    X_test,
    X_train,
    accuracy_score,
    confusion_matrix,
    f1_score,
    mo,
    precision_score,
    recall_score,
    y_test,
    y_train,
):
    from sklearn.ensemble import RandomForestClassifier

    # 1. Configuration du modèle
    # n_estimators=100 : On crée 100 arbres de décision (standard)
    # n_jobs=-1 : Utilise toute la puissance de ton PC
    rf_model = RandomForestClassifier(
        n_estimators=100, 
        random_state=42, 
        class_weight='balanced', 
        n_jobs=-1
    )

    # 2. Entraînement
    rf_model.fit(X_train, y_train)

    # 3. Prédiction
    y_pred_rf = rf_model.predict(X_test)

    # 4. Calcul des métriques pour le RF
    acc_rf = accuracy_score(y_test, y_pred_rf)
    prec_rf = precision_score(y_test, y_pred_rf)
    rec_rf = recall_score(y_test, y_pred_rf)
    f1_rf = f1_score(y_test, y_pred_rf)
    conf_matrix_rf = confusion_matrix(y_test, y_pred_rf)

    # 5. Affichage des résultats
    mo.md(f"""
    **Résultats du Random Forest**

    - **Accuracy** : {acc_rf:.2%}
    - **Precision** : {prec_rf:.2%}
    - **Recall** : {rec_rf:.2%}
    - **F1-Score** : {f1_rf:.2%}

    **Matrice de Confusion :**
    {conf_matrix_rf}
    """)

    return


if __name__ == "__main__":
    app.run()
