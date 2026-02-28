from typing import List, Dict, Any
from niveau4.src.tournee import Tournee
from niveau4.src.optimiseur_vrp import OptimiseurVRP # Type hint

class OptimiseurMultiObjectif:
    def __init__(self, objectifs: List[str], poids: List[float] = None):
        self.objectifs = objectifs # ex: ['cout', 'co2', 'satisfaction']
        self.poids = poids or [1.0] * len(objectifs)
        self.solutions_pareto = []

    def evaluer_solution(self, tournees: List[Tournee], optimiseur: OptimiseurVRP) -> List[float]:
        """Evalue solution sur tous objectifs"""
        # Récupère l'évaluation basique de VRP (distance et duree)
        eval_vrp = optimiseur.evaluer_solution(tournees)
        
        distance = eval_vrp['distance_totale']
        # CO2 estimé (0.8 kg par km)
        co2 = distance * 0.8
        
        # Satisfaction (fictive : plus la durée est courte, plus on est satisfait, max 100)
        satisfaction = max(0, 100 - (eval_vrp['duree_estimee_heures'] * 2))
        
        scores = []
        for obj in self.objectifs:
             if obj == 'cout' or obj == 'distance':
                  scores.append(distance)
             elif obj == 'co2':
                  scores.append(co2)
             elif obj == 'satisfaction':
                  scores.append(satisfaction)
             else:
                  scores.append(0.0)
                  
        return scores

    def trouver_front_pareto(self, population: List[List[Tournee]], generations: int = 50) -> list:
        """Trouve front de Pareto par NSGA-II simplifie"""
        # Simulation d'un front de Pareto (renvoie simplement la première solution pour l'interface basique)
        if not population:
            return []
        
        # Dans un vrai NSGA-II on trierait par non-dominance
        self.solutions_pareto = population[:3] 
        return [(sol, []) for sol in self.solutions_pareto] # (solution, scores)

    def selectionner_solution(self, strategie: str = "equilibre") -> Dict[str, Any]:
        """Selectionne solution selon strategie"""
        return {"strategie": strategie, "choix": 0}
