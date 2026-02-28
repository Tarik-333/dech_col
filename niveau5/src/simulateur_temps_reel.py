import datetime
from typing import Dict, List, Any
from niveau4.src.optimiseur_vrp import OptimiseurVRP
from niveau5.src.capteur_iot import CapteurIoT

class SimulateurTempsReel:
    def __init__(self, optimiseur: OptimiseurVRP, capteurs: Dict[int, CapteurIoT], heure_debut: str = "08:00"):
        self.optimiseur = optimiseur
        self.capteurs = capteurs # {point_id: CapteurIoT}
        self.heure_actuelle = datetime.datetime.strptime(heure_debut, "%H:%M")
        self.evenements = []
        self.tournees_en_cours = []

    def ajouter_evenement(self, type_event: str, details: dict) -> None:
        """Ajoute evenement (panne, trafic, demande speciale)"""
        self.evenements.append({
             "horloge": self.heure_actuelle.strftime("%H:%M"),
             "type": type_event,
             "details": details
        })

    def executer_pas_temps(self, duree_minutes: int = 15) -> Dict[str, Any]:
        """Execute un pas de simulation"""
        # 1. Avancer l'horloge
        self.heure_actuelle += datetime.timedelta(minutes=duree_minutes)
        
        # 2. Mettre à jour les capteurs
        alertes = []
        for c in self.capteurs.values():
             niveau = c.lire_niveau()
             if c.detecter_urgence():
                  alertes.append(c.point_id)
                  
        # 3. Retourner l'état
        return {
             "heure": self.heure_actuelle.strftime("%H:%M"),
             "alertes": alertes,
             "evenements_recents": self.evenements[-3:] # Les 3 derniers
        }

    def replanifier_urgence(self, points_urgents: List[int]) -> list:
        """Replanifie pour points urgents"""
        # Appel à l'optimiseur pour recalculer les tournées en incluant les points urgents
        # (Dans un vrai système dynamique, on modifierait les tournées en cours)
        # Ici on simule un recalcul complet
        return self.optimiseur.optimiser()
