from typing import List, Dict
from niveau1.src.graphe_routier import GrapheRoutier
from niveau2.src.camion import Camion
from niveau2.src.zone import Zone

class AffectateurBiparti:
    def __init__(self, camions: List[Camion], zones: List[Zone], graphe: GrapheRoutier):
        self.camions = {c.id: c for c in camions}
        self.zones = {z.id: z for z in zones}
        self.graphe = graphe
        # On suppose que le dépôt est le point 0 pour estimer les distances
        self.depot_id = 0

    def calculer_cout_affectation(self, camion_id: int, zone_id: int) -> float:
        """
        Calcule le cout d'affectation d'un camion à une zone.
        Ici, on s'appuie sur la distance depuis le dépôt vers le centre de la zone,
        plus le volume de la zone.
        On ajoute une grande pénalité si le camion ne peut pas accéder à cette zone.
        """
        camion = self.camions[camion_id]
        zone = self.zones[zone_id]
        
        if not camion.peut_servir_zone(zone_id):
            return float('inf')
            
        # Distance du dépôt au premier point de la zone (approximation)
        if hasattr(self.graphe, 'sommets') and 0 in self.graphe.sommets and len(zone.points) > 0:
            premier_point = zone.points[0]
            dist_aller, _ = self.graphe.plus_court_chemin(self.depot_id, premier_point)
            if dist_aller == float('inf'):
                 dist_aller = 100.0 # valeur par défaut si inatteignable (pour éviter crash)
        else:
            dist_aller = 20.0
            
        # Coût = (Distance Aller-Retour * 1.5€/km) + (Volume / 100 * Coût Fixe)
        cout = (dist_aller * 2 * 1.5) + (zone.volume_estime / 100 * (camion.cout_fixe / 100))
        return round(cout, 2)

    def affectation_gloutonne(self) -> Dict[int, List[int]]:
        """
        Affectation gloutonne basée sur le coût minimal et la capacité.
        Retour Retour: Dict[int, list[int]] {camion_id: [zone_ids]}
        """
        # Réinitialiser les charges
        for camion in self.camions.values():
            camion.reinitialiser_charge()
            
        affectations = {c_id: [] for c_id in self.camions}
        zones_non_affectees = []
        
        # Trier les zones par volume décroissant (les plus grosses d'abord)
        zones_triees = sorted(self.zones.values(), key=lambda z: z.volume_estime, reverse=True)
        
        for zone in zones_triees:
            meilleur_camion_id = -1
            meilleur_cout = float('inf')
            
            for camion in self.camions.values():
                # Vérifier capacité
                if not camion.peut_ajouter_charge(zone.volume_estime):
                    continue
                    
                # Vérifier coût et accessibilité
                cout = self.calculer_cout_affectation(camion.id, zone.id)
                if cout < meilleur_cout:
                    meilleur_cout = cout
                    meilleur_camion_id = camion.id
            
            if meilleur_camion_id != -1:
                affectations[meilleur_camion_id].append(zone.id)
                self.camions[meilleur_camion_id].ajouter_charge(zone.volume_estime)
            else:
                zones_non_affectees.append(zone.id)
                
        # Stocker pour analyse éventuelle
        self.dernieres_zones_non_affectees = zones_non_affectees
        return affectations

    def verifier_contraintes(self, affectation: Dict[int, List[int]]) -> bool:
        """
        Verifie capacite et accessibilite pour une affectation donnée
        """
        for camion_id, zones_ids in affectation.items():
            camion = self.camions[camion_id]
            charge_totale = sum(self.zones[z_id].volume_estime for z_id in zones_ids)
            
            # Vérifier capacité
            if charge_totale > camion.capacite:
                return False
                
            # Vérifier accessibilité
            for z_id in zones_ids:
                if not camion.peut_servir_zone(z_id):
                    return False
        return True

    def equilibrage_charges(self, affectation: Dict[int, List[int]]) -> Dict[int, List[int]]:
        """
        Tente de rééquilibrer les charges entre camions si la différence est trop grande.
        (Version simplifiée d'une recherche locale)
        """
        # Pour cet exemple glouton basique, on retourne la même affectation si elle est valide
        return affectation
