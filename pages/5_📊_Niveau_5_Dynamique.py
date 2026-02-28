import streamlit as st
import pandas as pd
import json
import time

from niveau1.src.graphe_routier import GrapheRoutier
from niveau1.src.point_collecte import PointCollecte
from niveau4.src.optimiseur_vrp import OptimiseurVRP
from niveau5.src.capteur_iot import CapteurIoT
from niveau5.src.simulateur_temps_reel import SimulateurTempsReel
from niveau5.src.dashboard_temps_reel import DashboardTempsReel

st.set_page_config(page_title="Niveau 5 : Dynamique", page_icon="📊", layout="wide")
st.title("📊 Niveau 5 : Dashboard Dynamique Multi-Critères")
st.markdown("Tour de contrôle : simulation en temps réel, capteurs IoT et remontée d'alertes.")

# Données d'exemple avec capteurs
DEFAULT_DATA = {
    "points_iot": [
        {"id": 1, "remplissage_initial": 45.0},
        {"id": 2, "remplissage_initial": 20.0},
        {"id": 3, "remplissage_initial": 75.0},
        {"id": 4, "remplissage_initial": 10.0},
        {"id": 5, "remplissage_initial": 60.0},
    ]
}

def load_sim(data):
    capteurs = {p["id"]: CapteurIoT(p["id"], p["remplissage_initial"]) for p in data["points_iot"]}
    # Graphe vide pour le layout
    g = GrapheRoutier()
    g.ajouter_sommet(PointCollecte(0,0,0,"Depot"))
    opt = OptimiseurVRP(g, []) 
    
    sim = SimulateurTempsReel(opt, capteurs, heure_debut="08:00")
    dash = DashboardTempsReel(sim)
    return sim, dash

if 'sim' not in st.session_state:
    st.session_state.sim, st.session_state.dash = load_sim(DEFAULT_DATA)
    st.session_state.historique_alertes = []

sim = st.session_state.sim
dash = st.session_state.dash

col1, col2 = st.columns([2, 1])

with col1:
    st.subheader(f"Horloge Système : {sim.heure_actuelle.strftime('%H:%M')}")
    
    # Affichage des capteurs
    data_capteurs = []
    for c_id, capteur in sim.capteurs.items():
         etat = "🟢 Normal"
         if capteur.taux_remplissage > 80:
             etat = "🔴 URGENT"
         elif capteur.taux_remplissage > 60:
             etat = "🟠 Attention"
             
         data_capteurs.append({
             "Point de Collecte (ID)": c_id,
             "Taux de Remplissage": f"{capteur.taux_remplissage:.1f} %",
             "État": etat
         })
         
    df_capteurs = pd.DataFrame(data_capteurs)
    st.dataframe(df_capteurs, use_container_width=True, hide_index=True)
    
    c_btn1, c_btn2, c_btn3 = st.columns(3)
    if c_btn1.button("▶️ Avancer le temps (+15 min)"):
         etat = sim.executer_pas_temps(duree_minutes=15)
         dash.mettre_a_jour()
         st.rerun()
         
    if c_btn2.button("⏩ Avancer d'1 heure (Simuler)"):
         for _ in range(4):
             sim.executer_pas_temps()
         dash.mettre_a_jour()
         st.rerun()
         
    if c_btn3.button("🔄 Réinitialiser la simulation"):
         st.session_state.sim, st.session_state.dash = load_sim(DEFAULT_DATA)
         st.session_state.historique_alertes = []
         st.rerun()

with col2:
    st.subheader("⚠️ Console d'Alertes")
    
    # KPIs fictifs pour la déco
    st.metric("Score de Satisfaction", f"{dash.metrics['satisfaction']:.1f}%", "-0.5%" if len(dash.alertes_actives)>0 else "+0.1%")
    
    # Affichage des alertes
    if dash.alertes_actives:
         for alerte in reversed(dash.alertes_actives):
              st.error(f"**{alerte['heure']}** - {alerte['message']}")
    else:
         st.success("Aucune alerte pour le moment.")
