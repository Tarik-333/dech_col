import json
from typing import Any, Dict, List, Tuple

from .camion import Camion
from .zone import Zone


def charger_donnees(chemin_fichier: str) -> Tuple[List[Camion], List[Zone], Dict[str, Any]]:
    """Charge les camions et les zones depuis input_niveau2.json"""
    with open(chemin_fichier, "r", encoding="utf-8") as f:
        data = json.load(f)

    camions = []
    for c_data in data.get("camions", []):
        camion = Camion(
            id_camion=c_data["id"],
            capacite=c_data["capacite"],
            cout_fixe=c_data.get("cout_fixe", 0),
            zone_accessible=c_data.get("zones_accessibles", [])
        )
        camions.append(camion)

    zones = []
    for z_data in data.get("zones", []):
        centre_x = z_data.get("centre", {}).get("x", 0.0)
        centre_y = z_data.get("centre", {}).get("y", 0.0)
        zone = Zone(
            id_zone=z_data["id"],
            points=z_data.get("points", []),
            volume_estime=z_data["volume_moyen"],
            centre_x=centre_x,
            centre_y=centre_y
        )
        zones.append(zone)

    contraintes = data.get("contraintes", {})
    return camions, zones, contraintes


def sauvegarder_resultat(chemin_fichier: str, affectation: Dict[int, List[int]], 
                        camions: List[Camion], zones: List[Zone]):
    """Sauvegarde les résultats d'affectation dans output_niveau2.json"""
    dict_zones = {z.id: z for z in zones}
    dict_camions = {c.id: c for c in camions}
    
    resultat = {
        "affectation": [],
        "statistiques": {}
    }
    
    zones_affectees_total = 0
    charges_totales = []
    
    for camion_id, liste_zones_ids in affectation.items():
        if not liste_zones_ids:
            continue
            
        camion = dict_camions[camion_id]
        charge_totale = sum(dict_zones[z_id].volume_estime for z_id in liste_zones_ids)
        pourcentage_utilisation = (charge_totale / camion.capacite) * 100 if camion.capacite > 0 else 0
        
        # Le cout estimé c'est le cout fixe du camion + une distance fictive au centre.
        # Reprendre l'heuristique de l'affectateur (simplifiée ici)
        distance_totale = sum(
            ((dict_zones[z_id].centre[0]**2 + dict_zones[z_id].centre[1]**2)**0.5) 
            for z_id in liste_zones_ids
        )
        cout_estime = camion.cout_fixe + distance_totale
        
        resultat["affectation"].append({
            "camion_id": camion_id,
            "zones_affectees": liste_zones_ids,
            "charge_totale": round(charge_totale, 2),
            "cout_estime": round(cout_estime, 2),
            "pourcentage_utilisation": round(pourcentage_utilisation, 2)
        })
        
        zones_affectees_total += len(liste_zones_ids)
        charges_totales.append(charge_totale)
        
    # Statistiques
    nb_camions_utilises = sum(1 for z_list in affectation.values() if z_list)
    charge_moyenne = sum(charges_totales) / nb_camions_utilises if nb_camions_utilises > 0 else 0
    
    # Calcul de l'écart-type
    ecart_type = 0
    if nb_camions_utilises > 0:
        variance = sum((c - charge_moyenne) ** 2 for c in charges_totales) / nb_camions_utilises
        ecart_type = variance ** 0.5
        
    toutes_zones = set(z.id for z in zones)
    zones_affectees_set = set(z_id for z_list in affectation.values() for z_id in z_list)
    zones_non_affectees = list(toutes_zones - zones_affectees_set)
    
    resultat["statistiques"] = {
        "nombre_camions_utilises": nb_camions_utilises,
        "charge_moyenne": round(charge_moyenne, 2),
        "ecart_type_charge": round(ecart_type, 2),
        "zones_non_affectees": sorted(zones_non_affectees)
    }
    
    with open(chemin_fichier, "w", encoding="utf-8") as f:
        json.dump(resultat, f, indent=4, ensure_ascii=False)
