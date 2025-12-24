# 📦 Olist Order Delay Predictor

## 📋 Description du Projet
Ce projet vise à prédire si une commande e-commerce (Olist) sera livrée en retard ou non.
L'objectif est d'identifier les commandes à risque dès l'achat pour permettre au service client d'agir proactivement.

L'application a été construite suivant une pipeline Data Engineering et Machine Learning complète.

🔗 **Lien de l'application :** [Accéder à l'application Streamlit](https://olist-delay-predictor-mgkat.streamlit.app/)

## 🛠️ Stack Technique
* **Data Engineering :** DuckDB & SQL (Transformation d'un schéma en étoile vers une table analytique flat).
* **Machine Learning :** Scikit-Learn (Logistic Regression, Random Forest).
* **App Web :** Streamlit.
* **Langage :** Python.

## 🧠 Méthodologie
1.  **Data Processing :** Nettoyage des données, jointures SQL complexes et agrégations.
2.  **Split Temporel :** Utilisation d'une coupure temporelle stricte (Train sur le passé, Test sur le futur) pour éviter le Data Leakage (contrairement à un `train_test_split` aléatoire).
3.  **Gestion du Déséquilibre :** La classe "Retard" ne représente que ~8% des données. Utilisation de `class_weight='balanced'` et ajustement des seuils de décision.

## 📊 Résultats & Conclusion
Nous avons comparé deux approches :
* **Logistic Regression (Baseline) :** Recall ~31%, Précision ~4%.
* **Random Forest :** Recall ~11% (après ajustement du seuil).

**Conclusion Business :**
Le modèle arrive à détecter certains retards, mais le taux de faux positifs reste élevé.
L'analyse montre que les features transactionnelles (Prix, Poids, Nombre d'items) ne suffisent pas à expliquer les retards logistiques.
**Prochaine étape recommandée :** Intégrer les données de géolocalisation pour calculer la distance exacte entre le vendeur et le client (Feature manquante critique).

## Comment lancer le projet en local

1. Clonez le repo :
   ```bash
   git clone [https://github.com/MGKAT/olist-delay-predictor.git](https://github.com/MGKAT/olist-delay-predictor.git)