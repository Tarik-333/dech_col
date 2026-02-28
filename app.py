import streamlit as st

st.set_page_config(
    page_title="Optimisation Tournées de Collecte",
    page_icon="♻️",
    layout="wide",
)

st.title("♻️ Système d’Optimisation des Tournées de Collecte")
st.markdown("### VillePropre - Projet de Fin de Module")

st.info("👈 Utilisez le menu latéral pour naviguer entre les différents niveaux d'optimisation du projet.")

st.markdown("""
### Architecture Interactive (5 niveaux)
* **Niveau 1** : Modèle de Base - Réseau Routier (Calculs de distances et chemins optimaux).
* **Niveau 2** : Affectation Camion ↔ Zone (Équilibrage et répartition).
* **Niveau 3** : Modèle Temporel (Planification par créneaux horaires).
* **Niveau 4** : VRP Enrichi avec Points Réels (Optimisation des tournées complètes).
* **Niveau 5** : Système Dynamique Multi-Critères (IoT et Temps Réel).
""")
