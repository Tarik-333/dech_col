from datetime import datetime
from typing import Dict, List, Tuple

from .creneau import CreneauHoraire

class ContrainteTemporelle:
    def __init__(self):
        # {zone_id: (debut_str, fin_str)}
        self.fenetres_zone: Dict[int, Tuple[str, str]] = {}
        # {camion_id: [(debut_str, duree_h)]}
        self.pauses_camion: Dict[int, List[Tuple[str, float]]] = {}
        # {(zone_id, creneau_id): niveau_congestion}
        self.congestion: Dict[Tuple[int, int], float] = {}
        
    def est_realisable(self, camion_id: int, zone_id: int, creneau: CreneauHoraire) -> bool:
        """Verifie la faisabilite temporelle (fenetres et pauses)"""
        
        # 1. Verification de la fenetre de la zone
        if zone_id in self.fenetres_zone:
            f_debut_str, f_fin_str = self.fenetres_zone[zone_id]
            f_debut = datetime.strptime(f_debut_str, "%H:%M")
            f_fin = datetime.strptime(f_fin_str, "%H:%M")
            
            # Le créneau doit être entierement inclus dans la fenetre de la zone
            if creneau.debut < f_debut or creneau.fin > f_fin:
                return False
                
        # 2. Verification des pauses du camion
        if camion_id in self.pauses_camion:
            for p_debut_str, p_duree in self.pauses_camion[camion_id]:
                p_debut = datetime.strptime(p_debut_str, "%H:%M")
                p_fin = p_debut + timedelta(hours=p_duree)
                
                # S'il y a un chevauchement entre le creneau et la pause, c'est infeaisable
                if max(creneau.debut, p_debut) < min(creneau.fin, p_fin):
                    return False
                    
        return True

    def calculer_penalite(self, camion_id: int, zone_id: int, creneau: CreneauHoraire) -> float:
        """Calcule la pénalité temporelle due a la congestion (retard potentiel)"""
        niveau = self.congestion.get((zone_id, creneau.id), creneau.cout_congestion)
        
        # Heuristique basique : 
        # Congestion 1.0 = pas de pénalité
        # Congestion 1.5 = pénalité de 50% sur le temps de parcours (donc un coût)
        if niveau <= 1.0:
            return 0.0
            
        return (niveau - 1.0) * 100.0 # Facteur d'échelle arbitraire pour le coût
