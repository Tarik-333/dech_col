import streamlit as st
import pandas as pd
import json

from niveau1.src.graphe_routier import GrapheRoutier
from niveau1.src.point_collecte import PointCollecte
from niveau2.src.camion import Camion
from niveau4.src.optimiseur_vrp import OptimiseurVRP
from niveau4.src.visualiseur_tournees import VisualiseurTournees

st.set_page_config(page_title="Niveau 4 : VRP", page_icon="🗺️", layout="wide")
st.title("🗺️ Niveau 4 : VRP Enrichi (Vehicle Routing Problem)")
st.markdown("Création et optimisation des trajets complets pour chaque camion avec algorithmes heuristiques (Plus Proche Voisin, 2-opt).")

DEFAULT_DATA = {
    "camions": [
        {"id": 1, "capacite": 5000, "cout_fixe": 200},
        {"id": 2, "capacite": 3000, "cout_fixe": 150}
    ],
    "points": [
        {"id": 0, "x": 5.0, "y": 5.0, "nom": "Depot"},
        {"id": 1, "x": 1.0, "y": 8.0, "nom": "P1"},
        {"id": 2, "x": 3.0, "y": 9.0, "nom": "P2"},
        {"id": 3, "x": 8.0, "y": 8.0, "nom": "P3"},
        {"id": 4, "x": 9.0, "y": 4.0, "nom": "P4"},
        {"id": 5, "x": 7.0, "y": 1.0, "nom": "P5"},
        {"id": 6, "x": 2.0, "y": 2.0, "nom": "P6"},
        {"id": 7, "x": 4.0, "y": 5.0, "nom": "P7"},
        {"id": 8, "x": 1.5, "y": 4.5, "nom": "P8_Extra"},
        {"id": 9, "x": 8.5, "y": 2.0, "nom": "P9_Extra"},
        {"id": 10, "x": 6.5, "y": 8.5, "nom": "P10_Extra"},
        {"id": 11, "x": 3.5, "y": 1.5, "nom": "P11_Extra"},
        {"id": 12, "x": 5.5, "y": 9.0, "nom": "P12_Extra"}
    ]
}

def charger_graphe_camions(data):
    camions = [Camion(c["id"], c["capacite"], c["cout_fixe"]) for c in data["camions"]]
    graphe = GrapheRoutier()
    
    for p in data["points"]:
        graphe.ajouter_sommet(PointCollecte(p["id"], p["x"], p["y"], p["nom"]))
        
    # On ajoute des arêtes complètes (tous reliés à tous) pour simuler une ville où on peut aller partout
    points_ids = list(graphe.sommets.keys())
    for i in range(len(points_ids)):
        for j in range(i+1, len(points_ids)):
             dist = graphe.sommets[points_ids[i]].distance_vers(graphe.sommets[points_ids[j]])
             graphe.ajouter_arete(points_ids[i], points_ids[j], distance=dist)
             
    return camions, graphe

col1, col2 = st.columns([1, 2])

with col1:
    st.subheader("Configuration du Problème")
    use_default = st.checkbox("Utiliser les données de test (12 points, 2 camions)", value=True)
    json_data = DEFAULT_DATA
    if not use_default:
        uploaded = st.file_uploader("Fichier input_niveau4.json", type="json")
        if uploaded:
             json_data = json.load(uploaded)
             
    camions, graphe = charger_graphe_camions(json_data)
    
    st.write(f"**Configuration** : {len(graphe.sommets)-1} points à collecter pour {len(camions)} camions (Dépôt = Point 0).")
    
    algorithme_choisi = st.radio("Méthode d'Optimisation", ["Plus Proche Voisin (Glouton)", "Plus Proche Voisin + 2-opt"])
    
    lancer = st.button("Lancer l'Optimisation VRP", type="primary", use_container_width=True)

with col2:
    if lancer:
         import time
         with st.spinner("Calcul en cours..."):
             start_time = time.time()
             optimiseur = OptimiseurVRP(graphe, camions, depot_id=0)
             
             if algorithme_choisi == "Plus Proche Voisin (Glouton)":
                 tournees = optimiseur.construire_solution_initiale()
             else:
                 tournees = optimiseur.optimiser()
                 
             end_time = time.time()
             metrics = optimiseur.evaluer_solution(tournees)
             
             st.success(f"Optimisation terminée en {(end_time - start_time):.4f} secondes.")
             
             c1, c2, c3 = st.columns(3)
             c1.metric("Distance Totale (km)", f"{metrics['distance_totale']}")
             c2.metric("Durée Estimée (h)", f"{metrics['duree_estimee_heures']}")
             c3.metric("Camions Utilisés", f"{len([t for t in tournees if len(t.points)>2])}")

             st.subheader("Visualisation de la solution")
             visu = VisualiseurTournees(graphe)
             fig = visu.generer_carte(tournees, titre=f"Solution VRP: {algorithme_choisi}")
             st.pyplot(fig)
             
             # Tableau détaillé des tournées
             df_data = []
             for t in tournees:
                  # Exclure les camions restés au dépôt (tournee = [0, 0])
                  if len(t.points) > 2:
                      df_data.append({
                           "Camion ID": t.camion_id,
                           "Chemin": " ➔ ".join(map(str, t.points)),
                           "Distance (km)": f"{t.calculer_distance(graphe):.1f}"
                      })
             st.table(pd.DataFrame(df_data))
    else:
         st.info("Sélectionnez l'algorithme et cliquez sur Lancer l'Optimisation VRP pour voir les résultats et la carte routière interactive.")
