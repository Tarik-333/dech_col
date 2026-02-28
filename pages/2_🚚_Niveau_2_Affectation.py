import streamlit as st
import pandas as pd
import json

from commun.parseur_json import charger_json
from niveau1.src.graphe_routier import GrapheRoutier
from niveau1.src.point_collecte import PointCollecte
from niveau2.src.camion import Camion
from niveau2.src.zone import Zone
from niveau2.src.affectateur_biparti import AffectateurBiparti

st.set_page_config(page_title="Niveau 2 : Affectation", page_icon="🚚", layout="wide")
st.title("🚚 Niveau 2 : Affectation Camion ↔ Zone")
st.markdown("Algorithme d'affectation gloutonne sous contraintes de capacité et d'accès.")

DEFAULT_DATA = {
    "camions": [
        {"id": 1, "capacite": 5000, "cout_fixe": 200, "zones_accessibles": [1, 2, 3]},
        {"id": 2, "capacite": 3000, "cout_fixe": 150, "zones_accessibles": [1, 3]},
        {"id": 3, "capacite": 6000, "cout_fixe": 250, "zones_accessibles": [2]}
    ],
    "zones": [
        {"id": 1, "points": [1, 2, 3], "volume_moyen": 1200, "centre": {"x": 3.5, "y": 4.2}},
        {"id": 2, "points": [4, 5], "volume_moyen": 2500, "centre": {"x": 6.0, "y": 8.1}},
        {"id": 3, "points": [6], "volume_moyen": 4000, "centre": {"x": 1.0, "y": 2.0}}
    ]
}

def charger_donnees_niveau2(data):
    camions = []
    for c in data.get("camions", []):
         camions.append(Camion(c["id"], c["capacite"], c["cout_fixe"], c.get("zones_accessibles", [])))
         
    zones = []
    for z in data.get("zones", []):
         zones.append(Zone(z["id"], z["points"], z["volume_moyen"], z["centre"]["x"], z["centre"]["y"]))
    return camions, zones

col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("Données d'Entrée")
    use_default = st.checkbox("Utiliser les données par défaut de test", value=True)
    json_data = DEFAULT_DATA
    
    if not use_default:
        uploaded_file = st.file_uploader("Charger input_niveau2.json", type="json")
        if uploaded_file is not None:
             json_data = json.load(uploaded_file)
             
    camions, zones = charger_donnees_niveau2(json_data)
    
    # Affichage des camions
    df_camions = pd.DataFrame([{"ID": c.id, "Capacité (kg)": c.capacite, "Coût Fixe (€)": c.cout_fixe, "Zones Accessibles": str(c.zones_accessibles) if c.zones_accessibles else "Toutes"} for c in camions])
    st.write("**Camions disponibles :**")
    st.dataframe(df_camions, hide_index=True)
    
    # Affichage des zones
    df_zones = pd.DataFrame([{"ID Zone": z.id, "Volume (kg)": z.volume_estime, "Nb Points": len(z.points), "Centre (X,Y)": f"{z.centre[0]},{z.centre[1]}"} for z in zones])
    st.write("**Zones à collecter :**")
    st.dataframe(df_zones, hide_index=True)

with col2:
    st.subheader("Résultat de l'Affectation")
    if st.button("Lancer l'algorithme d'affectation", type="primary"):
        # On simule un graphe vide pour le niveau 2 (pour calculer les distances)
        graphe = GrapheRoutier()
        graphe.ajouter_sommet(PointCollecte(0, 0, 0, "Depot"))
        
        affectateur = AffectateurBiparti(camions, zones, graphe)
        resultats = affectateur.affectation_gloutonne()
        
        # Formatage des résultats
        stats_camions = []
        for c_id, z_ids in resultats.items():
            camion = affectateur.camions[c_id]
            charge = camion.charge_actuelle
            remplissage = (charge / camion.capacite) * 100 if camion.capacite > 0 else 0
            
            stats_camions.append({
                "Camion ID": c_id,
                "Zones Affectées": str(z_ids) if z_ids else "Aucune",
                "Charge (kg)": charge,
                "Capacité (kg)": camion.capacite,
                "Remplissage": f"{remplissage:.1f} %"
            })
            
        df_res = pd.DataFrame(stats_camions)
        st.dataframe(df_res.style.highlight_max(axis=0, subset=['Remplissage'], color='lightgreen'), hide_index=True)
        
        # Vérification contraintes
        est_valide = affectateur.verifier_contraintes(resultats)
        if est_valide:
             st.success("Toutes les contraintes (capacité et accessibilité) sont respectées.")
        else:
             st.error("Attention: certaines contraintes ne sont pas respectées.")
             
        # Zones non affectées
        if affectateur.dernieres_zones_non_affectees:
             st.warning(f"Zones non affectées (manque de capacité ou inaccessibles) : {affectateur.dernieres_zones_non_affectees}")
        else:
             st.info("Toutes les zones ont été affectées à un camion.")
