import heapq
from typing import Dict, List, Tuple
from niveau1.src.point_collecte import PointCollecte

class GrapheRoutier:
    def __init__(self):
        self.sommets: Dict[int, PointCollecte] = {} # Dict {id: PointCollecte}
        self.aretes: Dict[Tuple[int, int], float] = {}   # Dict {(id1, id2): distance}

    def ajouter_sommet(self, point: PointCollecte) -> None:
        """Ajoute un sommet au graphe"""
        self.sommets[point.id] = point

    def ajouter_arete(self, id1: int, id2: int, distance: float = None) -> None:
        """Ajoute une arete entre deux sommets. Calcule la distance euclidienne si non fournie."""
        if id1 not in self.sommets or id2 not in self.sommets:
            raise ValueError(f"Le sommet {id1} ou {id2} n'existe pas.")

        if distance is None:
            distance = self.sommets[id1].distance_vers(self.sommets[id2])

        # Graphe non orienté => on ajoute les deux sens
        self.aretes[(id1, id2)] = distance
        self.aretes[(id2, id1)] = distance
        
    def voisins_de(self, id_sommet: int) -> List[int]:
        """Retourne la liste des IDs des sommets voisins d'un sommet donné."""
        return [arete[1] for arete in self.aretes.keys() if arete[0] == id_sommet]

    def cout_arete(self, id1: int, id2: int) -> float:
        """Retourne le coût de l'arête entre deux sommets."""
        return self.aretes.get((id1, id2), float('inf'))

    def plus_court_chemin(self, depart: int, arrivee: int) -> Tuple[float, List[int]]:
        """Retourne (distance, chemin) avec l'algorithme de Dijkstra"""
        if depart not in self.sommets or arrivee not in self.sommets:
            return float('inf'), []

        # File de priorité pour Dijkstra: (distance_cumulée, sommet_actuel)
        a_visiter = [(0.0, depart)]
        
        # Distances minimales connues
        distances = {sommet_id: float('inf') for sommet_id in self.sommets}
        distances[depart] = 0.0
        
        # Pour reconstituer le chemin
        predecesseurs = {sommet_id: None for sommet_id in self.sommets}

        while a_visiter:
            dist_actuelle, u = heapq.heappop(a_visiter)

            # Si on arrive à destination
            if u == arrivee:
                break

            # Si on a trouvé un chemin plus court entre-temps, on ignore
            if dist_actuelle > distances[u]:
                continue

            # Explorer les voisins
            for v in self.voisins_de(u):
                poids = self.cout_arete(u, v)
                nouvelle_dist = distances[u] + poids
                
                # Si le nouveau chemin est meilleur, on met à jour
                # Attention aux erreurs de précision flottante
                if nouvelle_dist < distances[v] - 1e-9:
                    distances[v] = nouvelle_dist
                    predecesseurs[v] = u
                    heapq.heappush(a_visiter, (nouvelle_dist, v))

        # Reconstitution du chemin
        if distances[arrivee] == float('inf'):
            return float('inf'), []
            
        chemin = []
        sommet_courant = arrivee
        while sommet_courant is not None:
            chemin.append(sommet_courant)
            sommet_courant = predecesseurs[sommet_courant]
            
        chemin.reverse()
        return round(distances[arrivee], 2), chemin

    def matrice_distances(self) -> List[List[float]]:
        """Retourne la matrice des distances entre tous les sommets"""
        ids = sorted(list(self.sommets.keys()))
        n = len(ids)
        matrice = [[0.0 for _ in range(n)] for _ in range(n)]
        
        for i, id1 in enumerate(ids):
            for j, id2 in enumerate(ids):
                if i == j:
                    matrice[i][j] = 0.0
                else:
                    dist, _ = self.plus_court_chemin(id1, id2)
                    matrice[i][j] = dist
                    
        return matrice
