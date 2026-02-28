import pytest
from niveau5.src.capteur_iot import CapteurIoT
from niveau5.src.simulateur_temps_reel import SimulateurTempsReel
from niveau5.src.optimiseur_multi_objectif import OptimiseurMultiObjectif
from niveau5.src.dashboard_temps_reel import DashboardTempsReel
from niveau4.src.optimiseur_vrp import OptimiseurVRP
from niveau1.src.graphe_routier import GrapheRoutier

def test_capteur_iot():
    c = CapteurIoT(1, 50.0)
    assert c.detecter_urgence() == False
    
    # Simuler remplissage fort
    c.taux_remplissage = 85.0
    assert c.detecter_urgence() == True
    
    # Estimation basique
    c.historique = [(0, 40.0), (3600, 45.0)] # +5% par heure
    assert c.estimer_taux_remplissage(2) == 95.0

def test_simulateur_et_dashboard():
    # Setup minimal
    g = GrapheRoutier()
    opt_vrp = OptimiseurVRP(g, []) # Pas de graphe réel nécessaire pour ce test unitaire
    
    c1 = CapteurIoT(1, 40.0)
    c2 = CapteurIoT(2, 78.0)
    
    sim = SimulateurTempsReel(opt_vrp, {1: c1, 2: c2})
    dash = DashboardTempsReel(sim)
    
    assert sim.heure_actuelle.strftime("%H:%M") == "08:00"
    
    # Avancer le temps de 1h (4 pas de 15min)
    for _ in range(4):
         sim.executer_pas_temps()
         
    # Le capteur 2 va sûrement dépasser 80%
    assert sim.heure_actuelle.strftime("%H:%M") == "09:00"
    
    # Mise à jour dashboard
    dash.mettre_a_jour()
    
    # On devrait avoir une alerte sur le point 2
    alertes = [a for a in dash.alertes_actives if "Point 2" in a['message']]
    assert len(alertes) > 0

def test_optimsateur_multi():
    opt_multi = OptimiseurMultiObjectif(["cout", "co2", "satisfaction"], [0.3, 0.3, 0.4])
    
    # Fausse pop
    pop = [[], []]
    front = opt_multi.trouver_front_pareto(pop)
    assert len(front) == 2
