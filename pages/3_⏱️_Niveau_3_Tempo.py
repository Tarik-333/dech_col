import streamlit as st
import pandas as pd
import json

from niveau1.src.graphe_routier import GrapheRoutier
from niveau1.src.point_collecte import PointCollecte
from niveau2.src.camion import Camion
from niveau2.src.zone import Zone
from niveau2.src.affectateur_biparti import AffectateurBiparti
from niveau3.src.creneau_horaire import CreneauHoraire
from niveau3.src.contrainte_temporelle import ContrainteTemporelle
from niveau3.src.planificateur_triparti import PlanificateurTriparti

st.set_page_config(page_title="Niveau 3 : Temps", page_icon="⏱️", layout="wide")
st.title("⏱️ Niveau 3 : Modèle Temporel (Créneaux)")
st.markdown("Intégration d'un horizon de temps et de contraintes temporelles sur les affectations.")

DEFAULT_DATA = {
    "camions": [
        {"id": 1, "capacite": 5000, "cout_fixe": 200},
        {"id": 2, "capacite": 3000, "cout_fixe": 150}
    ],
    "zones": [
        {"id": 1, "points": [1, 2], "volume_moyen": 1200, "centre": {"x": 3.5, "y": 4.2}},
        {"id": 2, "points": [3, 4], "volume_moyen": 2500, "centre": {"x": 6.0, "y": 8.1}},
        {"id": 3, "points": [5], "volume_moyen": 1000, "centre": {"x": 1.0, "y": 2.0}}
    ],
    "creneaux": [
        {"id": 1, "debut": "08:00", "fin": "10:00", "jour": "lundi"},
        {"id": 2, "debut": "10:00", "fin": "12:00", "jour": "lundi"},
        {"id": 3, "debut": "14:00", "fin": "16:00", "jour": "lundi"},
        {"id": 4, "debut": "08:00", "fin": "10:00", "jour": "mardi"}
    ],
    "contraintes": {
        "fenetres_zone": [
            {"zone_id": 1, "debut": "06:00", "fin": "12:00"}
        ],
        "pauses_camion": [
            {"camion_id": 1, "debut": "12:00", "fin": "14:00"}
        ]
    }
}

def load_data(data):
    camions = [Camion(c["id"], c["capacite"], c["cout_fixe"]) for c in data["camions"]]
    zones = [Zone(z["id"], z["points"], z["volume_moyen"], z["centre"]["x"], z["centre"]["y"]) for z in data["zones"]]
    creneaux = [CreneauHoraire(c["id"], c["debut"], c["fin"], c["jour"]) for c in data["creneaux"]]
    
    ct = ContrainteTemporelle()
    for f in data["contraintes"].get("fenetres_zone", []):
        ct.ajouter_fenetre_zone(f["zone_id"], f["debut"], f["fin"])
        
    for p in data["contraintes"].get("pauses_camion", []):
        ct.ajouter_pause_camion(p["camion_id"], p["debut"], p["fin"])
        
    return camions, zones, creneaux, ct

col1, col2 = st.columns([1, 2])

with col1:
    st.subheader("Configuration")
    use_default = st.checkbox("Utiliser les données de test", value=True)
    json_data = DEFAULT_DATA
    if not use_default:
        json_data = json.load(st.file_uploader("Fichier input_niveau3.json", type="json"))
        
    camions, zones, creneaux, ct = load_data(json_data)
    
    st.write(f"**Camions**: {len(camions)} | **Zones**: {len(zones)} | **Créneaux**: {len(creneaux)}")
    
    # Affichage des créneaux
    df_creneaux = pd.DataFrame([{"ID": c.id, "Jour": c.jour, "Horaire": f"{c.debut.strftime('%H:%M')} - {c.fin.strftime('%H:%M')}"} for c in creneaux])
    st.dataframe(df_creneaux, hide_index=True)
    
    # Affichage des contraintes
    st.write("**Contraintes actives :**")
    st.json(json_data["contraintes"])

with col2:
    st.subheader("Planification Tripartite")
    
    if st.button("Générer le Planning", type="primary"):
        graphe = GrapheRoutier()
        graphe.ajouter_sommet(PointCollecte(0,0,0,"Depot"))
        
        aff = AffectateurBiparti(camions, zones, graphe)
        planificateur = PlanificateurTriparti(aff, ct)
        planificateur.ajouter_creneaux(creneaux)
        
        plan = planificateur.generer_plan_optimal()
        evaluation = planificateur.evaluer_plan(plan)
        
        col_m1, col_m2, col_m3 = st.columns(3)
        col_m1.metric("Taux d'occupation", f"{evaluation['taux_occupation']}%")
        col_m2.metric("Coût estimé", f"{evaluation['cout_estime']} €")
        col_m3.metric("Pénalités (congestion)", f"{evaluation['penalite_congestion']}")
        
        st.markdown("### Emploi du temps")
        
        # Reformater le plan pour un affichage propre par jour
        for jour, taches in plan.items():
            if jour == "non_planifiees":
                if taches:
                    st.error(f"**Échecs de planification :** {len(taches)} zones n'ont pas trouvé de créneau compatible avec leur camion.")
                    st.dataframe(pd.DataFrame(taches))
                continue
                
            st.markdown(f"#### 📅 {jour.capitalize()}")
            if not taches:
                st.info("Aucune activité.")
            else:
                df_jour = pd.DataFrame(taches)
                df_jour = df_jour.rename(columns={"camion_id": "Camion", "zone_id": "Zone", "heure_estimee": "Heure Début"})
                # On rajoute la fenetre du creneau
                df_jour["Créneau"] = df_jour["creneau_id"].apply(lambda id_c: str(planificateur.creneaux[id_c]))
                st.dataframe(df_jour.drop(columns=["creneau_id"]), hide_index=True)
