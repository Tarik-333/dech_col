import pytest
from niveau4.src.tournee import Tournee
from niveau4.src.optimiseur_vrp import OptimiseurVRP
from niveau1.src.point_collecte import PointCollecte
from niveau1.src.graphe_routier import GrapheRoutier
from niveau2.src.camion import Camion

def test_tournee_distance():
    g = GrapheRoutier()
    g.ajouter_sommet(PointCollecte(0, 0, 0))
    g.ajouter_sommet(PointCollecte(1, 10, 0))
    g.ajouter_sommet(PointCollecte(2, 10, 10))
    g.ajouter_arete(0, 1, 10.0)
    g.ajouter_arete(1, 2, 10.0)
    
    t = Tournee(1, [0, 1, 2])
    dist = t.calculer_distance(g)
    assert dist == 20.0

def test_optimiseur_vrp_2opt():
    g = GrapheRoutier()
    # Un carré 0 -> 1 -> 2 -> 3
    # Si le chemin fait 0 -> 2 -> 1 -> 3 -> 0 (croisement), 2opt doit le réparer en 0 -> 1 -> 2 -> 3 -> 0
    g.ajouter_sommet(PointCollecte(0, 0, 0))
    g.ajouter_sommet(PointCollecte(1, 0, 10))
    g.ajouter_sommet(PointCollecte(2, 10, 10))
    g.ajouter_sommet(PointCollecte(3, 10, 0))
    
    # Aretes directes (cotes) = 10
    g.ajouter_arete(0, 1, 10.0)
    g.ajouter_arete(1, 2, 10.0)
    g.ajouter_arete(2, 3, 10.0)
    g.ajouter_arete(3, 0, 10.0)
    
    # Diagonales = 14.14
    g.ajouter_arete(0, 2, 14.14)
    g.ajouter_arete(1, 3, 14.14)
    
    # Chemin initial croisé : 0 -> 2 -> 1 -> 3 -> 0
    # Distance = 14.14 + 10(2->1) + 14.14 + 10(3->0) = ~48.28
    t_croisee = Tournee(1, [0, 2, 1, 3, 0])
    dist_initiale = t_croisee.calculer_distance(g)
    
    opt = OptimiseurVRP(g, [])
    t_opt = opt.algorithme_2opt(t_croisee)
    
    dist_finale = t_opt.calculer_distance(g)
    
    # Le chemin optimal (0->1->2->3->0 ou inverse) fait 40 de distance
    assert dist_finale < dist_initiale
    assert dist_finale == 40.0
