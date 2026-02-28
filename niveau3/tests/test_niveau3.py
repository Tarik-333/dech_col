import pytest
from niveau3.src.creneau_horaire import CreneauHoraire
from niveau3.src.contrainte_temporelle import ContrainteTemporelle
from niveau3.src.planificateur_triparti import PlanificateurTriparti
from niveau2.src.camion import Camion
from niveau2.src.zone import Zone
from niveau2.src.affectateur_biparti import AffectateurBiparti
from niveau1.src.graphe_routier import GrapheRoutier

def test_creneau_duree_chevauchement():
    c1 = CreneauHoraire(1, "08:00", "10:00", "lundi")
    c2 = CreneauHoraire(2, "09:00", "11:00", "lundi")
    c3 = CreneauHoraire(3, "10:00", "12:00", "lundi")
    c4 = CreneauHoraire(4, "08:00", "10:00", "mardi")
    
    assert c1.duree() == 2.0
    assert c1.chevauche(c2) == True
    assert c1.chevauche(c3) == False
    assert c1.chevauche(c4) == False

def test_contraintes_temporelles():
    ct = ContrainteTemporelle()
    c_mmatin = CreneauHoraire(1, "08:00", "10:00", "lundi")
    c_aprem = CreneauHoraire(2, "14:00", "16:00", "lundi")
    
    # Zone accepte de 07h à 12h
    ct.ajouter_fenetre_zone(1, "07:00", "12:00")
    
    assert ct.est_realisable(camion_id=1, zone_id=1, creneau=c_mmatin) == True
    assert ct.est_realisable(camion_id=1, zone_id=1, creneau=c_aprem) == False

    # Pause Camion de 09h à 10h
    ct.ajouter_pause_camion(1, "09:00", "10:00")
    # Le creneau matin [08:00-10:00] chevauche la pause [09:00-10:00]
    assert ct.est_realisable(camion_id=1, zone_id=1, creneau=c_mmatin) == False

def test_planificateur_triparti():
    c1 = Camion(1, 1000.0, 50.0)
    z1 = Zone(1, [1, 2], 600.0, 10, 10)
    g = GrapheRoutier()
    
    aff = AffectateurBiparti([c1], [z1], g)
    ct = ContrainteTemporelle()
    
    planificateur = PlanificateurTriparti(aff, ct)
    
    creneaux = [
        CreneauHoraire(1, "08:00", "10:00", "lundi"),
        CreneauHoraire(2, "10:00", "12:00", "lundi")
    ]
    planificateur.ajouter_creneaux(creneaux)
    
    plan = planificateur.generer_plan_optimal()
    assert "lundi" in plan
    
    evaluation = planificateur.evaluer_plan(plan)
    assert evaluation["taux_occupation"] == 100.0
