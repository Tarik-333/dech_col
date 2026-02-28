import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt
import pandas as pd
import json

from commun.parseur_json import charger_json
from niveau1.src.point_collecte import PointCollecte
from niveau1.src.graphe_routier import GrapheRoutier

st.set_page_config(page_title="Niveau 1 : Réseau Routier", page_icon="📍", layout="wide")
st.title("📍 Niveau 1 : Modèle de Base - Réseau Routier")
st.markdown("Modélisation de la ville avec calcul des plus courts chemins.")

# Données d'exemple intégrées pour fonctionner directement sans fichier
DEFAULT_DATA = {
    "depot": {"id": 0, "x": 0, "y": 0, "nom": "Centre de traitement"},
    "points_collecte": [
        {"id": 1, "x": 2.5, "y": 3.1, "nom": "Quartier Nord"},
        {"id": 2, "x": 5.2, "y": 4.8, "nom": "Centre Ville"},
        {"id": 3, "x": 7.8, "y": 1.2, "nom": "Zone Industrielle"},
        {"id": 4, "x": 1.0, "y": 8.0, "nom": "Quartier Ouest"},
        {"id": 5, "x": 8.0, "y": 7.0, "nom": "Quartier Est"}
    ],
    "connexions": [
        {"depart": 0, "arrivee": 1, "distance": None},
        {"depart": 1, "arrivee": 2, "distance": 4.2},
        {"depart": 2, "arrivee": 3, "distance": None},
        {"depart": 0, "arrivee": 4, "distance": None},
        {"depart": 1, "arrivee": 4, "distance": None},
        {"depart": 2, "arrivee": 5, "distance": None},
        {"depart": 4, "arrivee": 5, "distance": None}
    ]
}

def load_graph(data):
    g = GrapheRoutier()
    # Dépôt
    d = data["depot"]
    g.ajouter_sommet(PointCollecte(d["id"], d["x"], d["y"], d["nom"]))
    
    # Points
    for p in data["points_collecte"]:
        g.ajouter_sommet(PointCollecte(p["id"], p["x"], p["y"], p["nom"]))
        
    # Connexions
    for c in data["connexions"]:
        dist = c.get("distance")
        if dist is not None:
             g.ajouter_arete(c["depart"], c["arrivee"], distance=dist)
        else:
             g.ajouter_arete(c["depart"], c["arrivee"])
    return g

def tracer_graphe(graphe_routier: GrapheRoutier, chemin_surligne=None):
    fig, ax = plt.subplots(figsize=(10, 6))
    G = nx.Graph()
    pos = {}
    labels = {}
    
    # Ajout des nœuds
    for p_id, p in graphe_routier.sommets.items():
        G.add_node(p_id)
        pos[p_id] = (p.x, p.y)
        labels[p_id] = f"{p.nom}\n(ID: {p.id})"
        
    # Ajout des arêtes
    for (u, v), poids in graphe_routier.aretes.items():
        if u < v:  # Éviter de dessiner les 2 sens
            G.add_edge(u, v, weight=poids)
            
    # Dessin des nœuds (rouge = dépôt, bleu = normal)
    node_colors = ['red' if node == 0 else 'skyblue' for node in G.nodes()]
    nx.draw_networkx_nodes(G, pos, node_color=node_colors, node_size=700, ax=ax)
    
    # Dessin des arêtes normales
    nx.draw_networkx_edges(G, pos, edge_color='gray', ax=ax)
    
    # Surlignage d'un chemin (Dijkstra)
    if chemin_surligne and len(chemin_surligne) > 1:
        edges_path = [(chemin_surligne[i], chemin_surligne[i+1]) for i in range(len(chemin_surligne)-1)]
        nx.draw_networkx_edges(G, pos, edgelist=edges_path, edge_color='green', width=3, ax=ax)
        
    # Étiquettes
    nx.draw_networkx_labels(G, pos, labels, font_size=9, ax=ax)
    edge_labels = nx.get_edge_attributes(G, 'weight')
    edge_labels = {k: f"{v:.1f}" for k, v in edge_labels.items()}
    nx.draw_networkx_edge_labels(G, pos, edge_labels=edge_labels, ax=ax)
    
    ax.set_title("Carte du Réseau Routier")
    ax.axis('off')
    return fig

col1, col2 = st.columns([1, 2])
with col1:
    st.subheader("Configuration")
    use_default = st.checkbox("Utiliser les données par défaut", value=True)
    json_data = DEFAULT_DATA
    
    if not use_default:
        uploaded_file = st.file_uploader("Charger input_niveau1.json", type="json")
        if uploaded_file is not None:
             json_data = json.load(uploaded_file)
    
    graphe = load_graph(json_data)
    
    st.markdown("---")
    st.subheader("Plus Court Chemin (Dijkstra)")
    points_ids = list(graphe.sommets.keys())
    
    depart = st.selectbox("Point de départ", points_ids, index=0)
    arrivee = st.selectbox("Point d'arrivée", points_ids, index=len(points_ids)-1)
    
    dist_calc = 0
    chemin_calc = []
    if depart != arrivee:
        dist_calc, chemin_calc = graphe.plus_court_chemin(depart, arrivee)
        st.success(f"Distance: **{dist_calc} km**")
        st.info(f"Chemin: {' ➔ '.join(map(str, chemin_calc))}")

with col2:
    st.subheader("Visualisation")
    fig = tracer_graphe(graphe, chemin_surligne=chemin_calc)
    st.pyplot(fig)
    
    st.subheader("Matrice des Distances")
    mat_dist = graphe.matrice_distances()
    df_dist = pd.DataFrame(mat_dist, index=points_ids, columns=points_ids)
    st.dataframe(df_dist.style.format("{:.1f}"), use_container_width=True)
