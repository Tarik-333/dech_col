import pytest
import math
from niveau1.src.point_collecte import PointCollecte
from niveau1.src.graphe_routier import GrapheRoutier

def test_point_collecte_creation():
    p = PointCollecte(1, 10.0, 20.0, "Test")
    assert p.id == 1
    assert p.x == 10.0
    assert p.y == 20.0
    assert p.nom == "Test"

def test_distance_euclidienne():
    p1 = PointCollecte(1, 0.0, 0.0)
    p2 = PointCollecte(2, 3.0, 4.0)
    assert p1.distance_vers(p2) == 5.0

def test_graphe_routier_ajout():
    g = GrapheRoutier()
    p1 = PointCollecte(1, 0, 0)
    p2 = PointCollecte(2, 10, 0)
    
    g.ajouter_sommet(p1)
    g.ajouter_sommet(p2)
    g.ajouter_arete(1, 2)
    
    assert 1 in g.sommets
    assert 2 in g.sommets
    assert (1, 2) in g.aretes
    assert (2, 1) in g.aretes
    assert g.aretes[(1, 2)] == 10.0

def test_plus_court_chemin_dijkstra():
    g = GrapheRoutier()
    p1 = PointCollecte(1, 0, 0)
    p2 = PointCollecte(2, 10, 0)
    p3 = PointCollecte(3, 10, 10)
    p4 = PointCollecte(4, 0, 10)
    
    g.ajouter_sommet(p1)
    g.ajouter_sommet(p2)
    g.ajouter_sommet(p3)
    g.ajouter_sommet(p4)
    
    g.ajouter_arete(1, 2)
    g.ajouter_arete(2, 3)
    g.ajouter_arete(1, 4)
    # Raccourci diagonal manuel
    g.ajouter_arete(1, 3, distance=12.0)
    
    dist, chemin = g.plus_court_chemin(1, 3)
    assert dist == 12.0
    assert chemin == [1, 3]

def test_matrice_distances():
    g = GrapheRoutier()
    p1 = PointCollecte(1, 0, 0)
    p2 = PointCollecte(2, 3, 4)
    
    g.ajouter_sommet(p1)
    g.ajouter_sommet(p2)
    g.ajouter_arete(1, 2)
    
    matrice = g.matrice_distances()
    assert len(matrice) == 2
    assert len(matrice[0]) == 2
    assert matrice[0][0] == 0.0
    assert matrice[0][1] == 5.0
    assert matrice[1][0] == 5.0
    assert matrice[1][1] == 0.0
