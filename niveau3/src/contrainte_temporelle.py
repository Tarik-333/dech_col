import datetime
from niveau3.src.creneau_horaire import CreneauHoraire

class ContrainteTemporelle:
    def __init__(self):
        self.fenetres_zone = {}      # {zone_id: (debut_str, fin_str)}
        self.pauses_camion = {}      # {camion_id: [(debut_str, fin_str)]}
        self.congestion = {}         # {(zone_id, creneau_id): niveau}

    def ajouter_fenetre_zone(self, zone_id: int, debut: str, fin: str):
         self.fenetres_zone[zone_id] = (debut, fin)
         
    def ajouter_pause_camion(self, camion_id: int, debut: str, fin: str):
         if camion_id not in self.pauses_camion:
              self.pauses_camion[camion_id] = []
         self.pauses_camion[camion_id].append((debut, fin))

    def est_realisable(self, camion_id: int, zone_id: int, creneau: CreneauHoraire) -> bool:
        """Verifie la faisabilite temporelle (si le camion peut collecter la zone sur ce créneau)"""
        
        # 1. Vérification fenêtre de la zone (la zone doit accepter des collectes)
        if zone_id in self.fenetres_zone:
            debut_zone, fin_zone = self.fenetres_zone[zone_id]
            dz = datetime.datetime.strptime(debut_zone, "%H:%M")
            fz = datetime.datetime.strptime(fin_zone, "%H:%M")
            
            # Le créneau de collecte doit être globalement dans la fenêtre d'ouverture
            if not (dz <= creneau.debut and creneau.fin <= fz):
                return False
                
        # 2. Vérification des pauses du camion (le créneau ne doit pas chevaucher une pause)
        if camion_id in self.pauses_camion:
            for p_debut, p_fin in self.pauses_camion[camion_id]:
                  pd = datetime.datetime.strptime(p_debut, "%H:%M")
                  pf = datetime.datetime.strptime(p_fin, "%H:%M")
                  
                  # Chevauchement avec pause ?
                  if not (creneau.fin <= pd or creneau.debut >= pf):
                      return False # Conflit avec la pause de ce camion
                      
        return True

    def calculer_penalite(self, camion_id: int, zone_id: int, creneau_id: int) -> float:
        """Calcule penalite temporelle (congestion par exemple)"""
        niveau_congestion = self.congestion.get((zone_id, creneau_id), 1.0)
        return (niveau_congestion - 1.0) * 10.0 # Arbitrairement: 10€ de pénalité par point de congestion > 1
