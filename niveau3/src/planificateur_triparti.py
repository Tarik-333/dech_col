from typing import Dict, List, Tuple
from niveau2.src.affectateur_biparti import AffectateurBiparti
from niveau3.src.contrainte_temporelle import ContrainteTemporelle
from niveau3.src.creneau_horaire import CreneauHoraire

class PlanificateurTriparti:
    def __init__(self, affectateur: AffectateurBiparti, contraintes: ContrainteTemporelle):
        self.affectateur = affectateur
        self.contraintes = contraintes
        self.creneaux = {} # {id_creneau: CreneauHoraire}
        
    def ajouter_creneaux(self, liste_creneaux: List[CreneauHoraire]):
        for c in liste_creneaux:
            self.creneaux[c.id] = c

    def generer_plan_optimal(self, horizon_jours: int = 7) -> Dict[str, List[Dict]]:
        """
        Génère un plan "optimal" (ici une heuristique de construction simple pour Streamlit)
        Retour: Dict[str, list] {"lundi": [affectations]}
        """
        # 1. On récupère l'affectation de base (quelle zone par quel camion)
        affectation_base = self.affectateur.affectation_gloutonne()
        
        # 2. Planification simple
        plan = {}
        
        for c_id, zones_ids in affectation_base.items():
            camion = self.affectateur.camions[c_id]
            
            for z_id in zones_ids:
                 # Chercher le premier créneau disponible et faisable pour cette paire (camion, zone)
                 # On trie les créneaux par jour pour simuler une semaine
                 creneaux_tries = sorted(self.creneaux.values(), key=lambda x: (x.jour, x.debut))
                 
                 affecte = False
                 for creneau in creneaux_tries:
                     if self.contraintes.est_realisable(c_id, z_id, creneau):
                         # On l'affecte au planning de ce jour
                         if creneau.jour not in plan:
                             plan[creneau.jour] = []
                             
                         plan[creneau.jour].append({
                             "camion_id": c_id,
                             "zone_id": z_id,
                             "creneau_id": creneau.id,
                             "heure_estimee": creneau.debut.strftime("%H:%M")
                         })
                         # Note: dans la réalité il faudrait gérer la durée de collecte pour éviter les chevauchements 
                         # d'affectation sur le MÊME camion, mais l'heuristique simple suffit ici.
                         affecte = True
                         break
                         
                 if not affecte:
                      # Si on arrive ici, la zone n'a pas pu être planifiée
                      if "non_planifiees" not in plan:
                           plan["non_planifiees"] = []
                      plan["non_planifiees"].append({"camion_id": c_id, "zone_id": z_id})

        self.dernier_plan = plan
        return plan

    def evaluer_plan(self, plan: Dict) -> Dict[str, float]:
        """Evalue qualite du plan (respect horaires, cout, etc.)"""
        # Ex: calculer le taux d'occupation, le cout total estimé
        total_zones = len(self.affectateur.zones)
        zones_planifiees = sum(len(affectations) for jour, affectations in plan.items() if jour != "non_planifiees")
        
        taux_occupation = (zones_planifiees / total_zones * 100) if total_zones > 0 else 0
        
        # Cout estimé basique = nombre d'affectation * cout horaire moyen (estimé à 50) + cout fixe
        cout_estime = sum(self.affectateur.camions[c_id].cout_fixe for c_id in self.affectateur.camions) + (zones_planifiees * 50)

        # Retard moyen fictif ou congestion basés sur les pénalités
        penalite_totale = 0
        for jour, affectations in plan.items():
            if jour != "non_planifiees":
                for aff in affectations:
                    penalite_totale += self.contraintes.calculer_penalite(aff["camion_id"], aff["zone_id"], aff["creneau_id"])

        return {
            "taux_occupation": round(taux_occupation, 2),
            "cout_estime": round(cout_estime, 2),
            "penalite_congestion": round(penalite_totale, 2)
        }
