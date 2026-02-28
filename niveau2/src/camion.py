from typing import List, Optional

class Camion:
    def __init__(self, id_camion: int, capacite: float, cout_fixe: float, zones_accessibles: Optional[List[int]] = None):
        self.id = id_camion
        self.capacite = capacite            # en kg
        self.cout_fixe = cout_fixe          # cout journalier
        self.zones_accessibles = zones_accessibles or []
        self.charge_actuelle = 0.0
        
    def peut_servir_zone(self, id_zone: int) -> bool:
        """Vérifie si le camion peut accéder à la zone (s'il n'y a pas de restrictions, il peut y aller)"""
        if not self.zones_accessibles:
            return True
        return id_zone in self.zones_accessibles

    def peut_ajouter_charge(self, charge: float) -> bool:
        """Vérifie si la capacité maximale n'est pas dépassée"""
        return self.charge_actuelle + charge <= self.capacite

    def ajouter_charge(self, charge: float):
        """Ajoute une charge au camion si possible"""
        if self.peut_ajouter_charge(charge):
            self.charge_actuelle += charge
        else:
            raise ValueError(f"Capacité dépassée pour le camion {self.id}")

    def reinitialiser_charge(self):
        """Remet la charge à zéro"""
        self.charge_actuelle = 0.0
        
    def __str__(self):
        return f"Camion {self.id} (Cap:{self.capacite}kg, Charge:{self.charge_actuelle}kg)"
