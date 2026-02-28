@echo off
echo ========================================================
echo Lancement du Systeme d'Optimisation des Tournees...
echo ========================================================
echo.

echo Verification des dependances en cours...
pip install -r requirements.txt
echo.

echo Lancement de l'interface graphique Streamlit...
python -m streamlit run app.py

pause
