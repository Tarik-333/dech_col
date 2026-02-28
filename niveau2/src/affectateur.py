import math
from typing import Dict, List

from .camion import Camion
from .zone import Zone


class AffectateurBiparti:
    def __init__(self, camions: List[Camion], zones: List[Zone]):
        self.camions = {c.id: c for c in camions}
        self.zones = {z.id: z for z in zones}

    def calculer_cout_affectation(self, camion_id: int, zone_id: int) -> float:
        """Calcule le coût d'affectation d'un camion à une zone"""
        if camion_id not in self.camions or zone_id not in self.zones:
            return float("inf")

        camion = self.camions[camion_id]
        zone = self.zones[zone_id]

        # Si le camion a une liste de zones accessibles et que la zone n'y est pas, coût infini
        if camion.zone_accessible and zone.id not in camion.zone_accessible:
            return float("inf")

        # Coût = Coût fixe du camion + une heuristique de distance depuis le dépôt (0,0) au centre de la zone
        # Dans un vrai graphe routier, on utiliserait le GrapheRoutier du Niveau 1.
        # Ici, on simplifie l'approche directe pour illustrer le graphe biparti.
        distance_depot = math.sqrt(zone.centre[0] ** 2 + zone.centre[1] ** 2)
        
        # Le coût pourrait être le coût fixe divisé par sa capacité (coût au kg) + coût distance
        # Pour simplifier et favoriser les petits camions d'abord s'ils sont suffisants :
        return camion.cout_fixe + distance_depot

    def affectation_gloutonne(self) -> Dict[int, List[int]]:
        """Affectation gloutonne basée sur le coût minimal"""
        affectation: Dict[int, List[int]] = {c.id: [] for c in self.camions.values()}
        
        # Réinitialiser les charges
        for c in self.camions.values():
            c.charge_actuelle = 0.0

        # Trier les zones par volume estimé décroissant (affecter les plus grosses en premier)
        zones_triees = sorted(self.zones.values(), key=lambda z: z.volume_estime, reverse=True)

        for zone in zones_triees:
            meilleur_camion_id = None
            cout_min = float("inf")

            for camion in self.camions.values():
                # Vérifier capacité
                if camion.charge_actuelle + zone.volume_estime <= camion.capacite:
                    cout = self.calculer_cout_affectation(camion.id, zone.id)
                    if cout < cout_min:
                        cout_min = cout
                        meilleur_camion_id = camion.id

            if meilleur_camion_id is not None:
                affectation[meilleur_camion_id].append(zone.id)
                self.camions[meilleur_camion_id].charge_actuelle += zone.volume_estime
            else:
                # Zone non affectée (par exemple: aucun camion n'a assez de capacité)
                print(f"Attention: Impossible d'affecter la zone {zone.id} (Volume: {zone.volume_estime})")

        return affectation

    def verifier_contraintes(self, affectation: Dict[int, List[int]]) -> bool:
        """Vérifie capacité et accessibilité"""
        valide = True
        for camion_id, zones_ids in affectation.items():
            camion = self.camions[camion_id]
            charge_calculee = sum(self.zones[z_id].volume_estime for z_id in zones_ids)
            
            if charge_calculee > camion.capacite:
                print(f"Erreur: Camion {camion_id} surchargé ({charge_calculee}/{camion.capacite})")
                valide = False
                
            for z_id in zones_ids:
                if camion.zone_accessible and z_id not in camion.zone_accessible:
                    print(f"Erreur: Camion {camion_id} n'a pas accès à la zone {z_id}")
                    valide = False
                    
        return valide

    def equilibrage_charges(self, affectation: Dict[int, List[int]]) -> Dict[int, List[int]]:
        """Rééquilibre les charges entre camions (heuristique simple)"""
        
        modification = True
        while modification:
            modification = False
            
            # Calculer la moyenne des charges actuelles
            charges = {c_id: sum(self.zones[z_id].volume_estime for z_id in z_list) 
                       for c_id, z_list in affectation.items()}
            
            if not charges:
                break
                
            moyenne = sum(charges.values()) / len(charges)
            
            # Trouver le camion le plus chargé et le moins chargé
            camion_max = max(charges, key=charges.get)
            camion_min = min(charges, key=charges.get)
            
            # On tente d'équilibrer si l'écart entre le max et le min justifie un transfert
            if affectation[camion_max] and (charges[camion_max] > moyenne):
                zones_camion_max = sorted([self.zones[z_id] for z_id in affectation[camion_max]], 
                                          key=lambda z: z.volume_estime, reverse=True)
                
                for zone_a_deplacer in zones_camion_max:
                    c_min = self.camions[camion_min]
                    
                    # Vérifier si c_min peut prendre la zone
                    capacite_ok = charges[camion_min] + zone_a_deplacer.volume_estime <= c_min.capacite
                    acces_ok = not c_min.zone_accessible or zone_a_deplacer.id in c_min.zone_accessible
                    
                    # Est-ce que ce transfert améliore effectivement l'écart entre les deux camions ?
                    nouvel_ecart = abs((charges[camion_max] - zone_a_deplacer.volume_estime) - 
                                     (charges[camion_min] + zone_a_deplacer.volume_estime))
                    ancien_ecart = abs(charges[camion_max] - charges[camion_min])
                    
                    if capacite_ok and acces_ok and nouvel_ecart < ancien_ecart:
                        # Déplacer
                        affectation[camion_max].remove(zone_a_deplacer.id)
                        affectation[camion_min].append(zone_a_deplacer.id)
                        modification = True
                        break # On a fait une modif, on recalcule depuis le début
                        
        return affectation
