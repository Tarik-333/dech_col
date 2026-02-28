#!/bin/bash
echo "========================================================"
echo "Lancement du Système d'Optimisation des Tournées..."
echo "========================================================"
echo ""

echo "Vérification des dépendances en cours..."
pip install -r requirements.txt
echo ""

echo "Lancement de l'interface graphique Streamlit..."
python3 -m streamlit run app.py
