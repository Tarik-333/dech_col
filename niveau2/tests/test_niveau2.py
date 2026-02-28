import pytest
from niveau2.src.camion import Camion
from niveau2.src.zone import Zone
from niveau2.src.affectateur_biparti import AffectateurBiparti
from niveau1.src.graphe_routier import GrapheRoutier
from niveau1.src.point_collecte import PointCollecte

def test_camion_capacite():
    c = Camion(1, 1000.0, 50.0)
    assert c.peut_ajouter_charge(500) == True
    c.ajouter_charge(500)
    assert c.charge_actuelle == 500
    assert c.peut_ajouter_charge(600) == False
    
def test_camion_accessibilite():
    c = Camion(1, 1000.0, 50.0, zones_accessibles=[1, 2])
    assert c.peut_servir_zone(1) == True
    assert c.peut_servir_zone(3) == False

def test_affectation_gloutonne_basique():
    c1 = Camion(1, 1000.0, 50.0)
    c2 = Camion(2, 500.0, 20.0)
    
    z1 = Zone(1, [1, 2], 600.0, 10, 10)
    z2 = Zone(2, [3, 4], 300.0, 20, 20)
    
    g = GrapheRoutier()
    g.ajouter_sommet(PointCollecte(0, 0, 0)) # depot
    
    aff = AffectateurBiparti([c1, c2], [z1, z2], g)
    res = aff.affectation_gloutonne()
    
    # La zone de 600kg DOIT aller dans le camion 1 (car camion 2 limité à 500)
    assert 1 in res[1]
    # La zone de 300kg ira probablement aussi dans le camion 1 pour minimiser ou c2
    assert aff.verifier_contraintes(res) == True

def test_affectation_echec_capacite_globale():
    c1 = Camion(1, 500.0, 50.0)
    z1 = Zone(1, [1], 600.0, 10, 10)
    
    aff = AffectateurBiparti([c1], [z1], GrapheRoutier())
    res = aff.affectation_gloutonne()
    
    assert res[1] == []
    assert 1 in aff.dernieres_zones_non_affectees
