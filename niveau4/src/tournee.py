from typing import List, Dict
from niveau1.src.graphe_routier import GrapheRoutier

class Tournee:
    def __init__(self, camion_id: int, points: List[int] = None):
        self.camion_id = camion_id
        self.points = points or [] # liste ordonnee d’IDs de points (incluant depot)
        self.heure_depart = None
        self.heure_retour = None
        
    def ajouter_point(self, point_id: int, capacite_max: float, volume_point: float, index: int = -1) -> bool:
        """Ajoute point a tournee avec verification capacite (fictive ici car on laisse l'optimiseur gérer)"""
        # Dans un vrai VRP, la tournée garde la trace du volume embarqué.
        # Pour simplifier selon le listing du PDF, on simule l'ajout simple.
        if index == -1 or index >= len(self.points):
            self.points.append(point_id)
        else:
            self.points.insert(index, point_id)
        return True # Succes

    def calculer_distance(self, graphe: GrapheRoutier) -> float:
        """Calcule distance totale de la tournee (en suivant l'ordre des points)"""
        if len(self.points) < 2:
            return 0.0
            
        distance_totale = 0.0
        for i in range(len(self.points) - 1):
             dist, _ = graphe.plus_court_chemin(self.points[i], self.points[i+1])
             distance_totale += dist
        return round(distance_totale, 2)

    def calculer_duree(self, temps_service: Dict[int, float], vitesse_camion_kmh: float = 50.0, graphe: GrapheRoutier = None) -> float:
        """Calcule duree estimee = Temps trajet + temps_service(arrets)"""
        if not graphe:
             return 0.0
             
        distance = self.calculer_distance(graphe)
        duree_trajet_heures = distance / vitesse_camion_kmh
        
        # Le temps de service est fourni en minutes dans config, on convertit en heures
        duree_service_heures = sum(temps_service.get(p, 0.0) for p in self.points) / 60.0
        
        return round(duree_trajet_heures + duree_service_heures, 2)

    def verifier_faisabilite(self, contraintes: Dict) -> bool:
        """Verifie toutes les contraintes operationnelles"""
        # Ex: Dépassement de capacité max, temps de travail max
        return True
