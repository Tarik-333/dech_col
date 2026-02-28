import random
from typing import List, Dict
from niveau1.src.graphe_routier import GrapheRoutier
from niveau2.src.camion import Camion
from niveau4.src.tournee import Tournee

class OptimiseurVRP:
    def __init__(self, graphe: GrapheRoutier, camions: List[Camion], depot_id: int = 0):
        self.graphe = graphe
        self.camions = camions
        self.depot_id = depot_id
        self.tournees = [] # List[Tournee]

    def _obtenir_points_a_visiter(self) -> List[int]:
        """Retourne tous les points du graphe sauf le dépôt"""
        return [p for p in self.graphe.sommets.keys() if p != self.depot_id]

    def construire_solution_initiale(self) -> List[Tournee]:
        """
        Construction gloutonne (plus proche voisin).
        Similaire à un VRP simple où chaque camion prend le point le plus proche de sa position actuelle.
        (Pour simplifier ici, on suppose la capacité non limitante ou déjà gérée en amont).
        """
        # Réinitialiser les tournées
        self.tournees = [Tournee(c.id, [self.depot_id]) for c in self.camions]
        
        points_restants = set(self._obtenir_points_a_visiter())
        
        if not points_restants:
             return self.tournees

        # Assigner tour à tour un point à un camion (round-robin)
        idx_camion = 0
        while points_restants:
             tournee = self.tournees[idx_camion]
             point_actuel = tournee.points[-1]
             
             # Chercher le point le plus proche
             meilleur_point = None
             meilleure_dist = float('inf')
             
             for p in points_restants:
                 dist = self.graphe.cout_arete(point_actuel, p)
                 if dist < meilleure_dist:
                     meilleure_dist = dist
                     meilleur_point = p
                     
             if meilleur_point is not None:
                  tournee.ajouter_point(meilleur_point, capacite_max=self.camions[idx_camion].capacite, volume_point=0) # volume_point fictif ici
                  points_restants.remove(meilleur_point)
                  
             idx_camion = (idx_camion + 1) % len(self.camions)

        # Faire revenir tous les camions au dépôt
        for t in self.tournees:
             t.ajouter_point(self.depot_id, capacite_max=0, volume_point=0)
             
        return self.tournees

    def algorithme_2opt(self, tournee: Tournee) -> Tournee:
        """
        Améliore une tournée par échanges 2-opt.
        Prend un chemin et essaie de décroiser les arêtes pour le raccourcir.
        """
        meilleure_distance = tournee.calculer_distance(self.graphe)
        meilleur_chemin = list(tournee.points)
        amelioration = True
        
        while amelioration:
             amelioration = False
             # Ne pas modifier le départ et l'arrivée (le dépôt)
             # On parcourt les sommets i et j à inverser : le segment [i, j-1]
             for i in range(1, len(meilleur_chemin) - 2):
                 for j in range(i + 1, len(meilleur_chemin) - 1):
                      
                      # Création du nouveau chemin en inversant le sous-segment
                      nouveau_chemin = meilleur_chemin[:]
                      nouveau_chemin[i:j+1] = list(reversed(meilleur_chemin[i:j+1]))
                      
                      # Evaluer la nouvelle distance
                      t_temp = Tournee(tournee.camion_id, nouveau_chemin)
                      nouvelle_dist = t_temp.calculer_distance(self.graphe)
                      
                      if nouvelle_dist < meilleure_distance:
                           meilleure_distance = nouvelle_dist
                           meilleur_chemin = nouveau_chemin
                           amelioration = True
                           break # Repartir du début après une amélioration
                 if amelioration:
                      break
                      
        tournee.points = meilleur_chemin
        return tournee

    def optimiser(self) -> List[Tournee]:
         """Construit une solution initiale puis l'optimise avec 2-opt"""
         self.construire_solution_initiale()
         for t in self.tournees:
              self.algorithme_2opt(t)
         return self.tournees

    def evaluer_solution(self, tournees: List[Tournee]) -> Dict[str, float]:
        """Evalue une solution complète"""
        distance_totale = sum(t.calculer_distance(self.graphe) for t in tournees)
        # Temps service fictif pour l'évaluation
        temps_service = {p: 5.0 for p in self._obtenir_points_a_visiter()} 
        duree_totale = sum(t.calculer_duree(temps_service=temps_service, graphe=self.graphe) for t in tournees)
        
        return {
            "distance_totale": round(distance_totale, 2),
            "duree_estimee_heures": round(duree_totale, 2)
        }
