import streamlit as st
import joblib
import pandas as pd

# Titre et config
st.set_page_config(page_title="Olist Delay Predictor", page_icon="📦")
st.title("📦 Olist : Prédiction de Retard")
st.write("Entrez les détails de la commande pour estimer le risque de retard.")

# 1. Chargement du modèle
try:
    model = joblib.load('models/olist_model.pkl')
except FileNotFoundError:
    st.error("Le fichier 'models/olist_model.pkl' est introuvable. Lancez d'abord l'entraînement.")
    st.stop()

# 2. Formulaire utilisateur (Features exactes du modèle)
with st.form("prediction_form"):
    col1, col2 = st.columns(2)
    
    with col1:
        approval_delay = st.number_input("Délai d'approbation (heures)", min_value=0.0, value=12.0)
        n_items = st.number_input("Nombre d'articles", min_value=1, value=1)
        total_price = st.number_input("Prix total des articles (€)", min_value=0.0, value=50.0)
        total_freight = st.number_input("Frais de port (€)", min_value=0.0, value=15.0)

    with col2:
        n_sellers = st.number_input("Nombre de vendeurs", min_value=1, value=1)
        total_payment = st.number_input("Montant total payé (€)", min_value=0.0, value=65.0)
        max_installments = st.number_input("Nombre de versements (installments)", min_value=1, value=1)
        n_payment_methods = st.number_input("Nb moyens de paiement", min_value=1, value=1)

    submit_btn = st.form_submit_button("🚀 Lancer la prédiction")

# 3. Résultat
if submit_btn:
    # Création du DataFrame avec les colonnes dans le BON ORDRE
    features = ['approval_delay', 'n_items', 'total_price', 'total_freight', 
                'n_sellers', 'total_payment_value', 'max_installments', 'n_payment_methods']
    
    input_data = pd.DataFrame([[
        approval_delay, n_items, total_price, total_freight, 
        n_sellers, total_payment, max_installments, n_payment_methods
    ]], columns=features)
    
    # Prédiction
    prediction = model.predict(input_data)[0]
    proba = model.predict_proba(input_data)[0][1] # Probabilité d'être en retard
    
    st.divider()
    
    if prediction == 1:
        st.error(f"🚨 **RISQUE DE RETARD ÉLEVÉ** (Probabilité : {proba:.1%})")
        st.write("Conseil : Vérifiez la logistique pour cette commande.")
    else:
        st.success(f"✅ **LIVRAISON PROBABLE À L'HEURE** (Probabilité de retard : {proba:.1%})")