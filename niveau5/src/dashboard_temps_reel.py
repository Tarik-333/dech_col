from typing import Dict, Any
from niveau5.src.simulateur_temps_reel import SimulateurTempsReel
import logging

class DashboardTempsReel:
    def __init__(self, simulateur: SimulateurTempsReel):
        self.simulateur = simulateur
        self.metrics = {
             'co2_total': 0.0,
             'cout_total': 0.0,
             'satisfaction': 100.0,
             'points_urgents': []
        }
        self.alertes_actives = [] # Liste de dictionnaires d'alertes

    def mettre_a_jour(self) -> None:
        """Met a jour tous les indicateurs (simulation)"""
        # Dans un cas réel, cette méthode lit les données du simulateur
        # et recalcule les métriques
        
        # Simuler une mise à jour: On récupère l'état du simulateur
        # (Dans notre implémentation basique du PDF, executer_pas_temps retourne l'état)
        # Mais ici on le simule par appel explicite ou lecture de variables
        self.metrics['points_urgents'] = []
        for c_id, capteur in self.simulateur.capteurs.items():
            if capteur.detecter_urgence():
                 self.metrics['points_urgents'].append(c_id)
                 self.alerter_operateur("urgence", 3, f"Point {c_id} plein ({capteur.taux_remplissage:.1f}%)")

    def generer_rapport(self, periode: str = "journalier") -> Dict[str, Any]:
        """Genere rapport detaille"""
        # Résumé des alertes et des métriques
        return {
             "periode": periode,
             "metrics_finales": self.metrics,
             "nombre_alertes_jour": len(self.alertes_actives)
        }

    def alerter_operateur(self, type_alerte: str, severite: int, message: str = "") -> None:
        """Genere alerte pour operateur"""
        # On vérifie si l'Alerte est nouvelle pour ne pas spammer
        nouvelle_alerte = {"type": type_alerte, "severite": severite, "message": message, "heure": self.simulateur.heure_actuelle.strftime("%H:%M")}
        
        # Si c'est la meme alerte générée juste avant, on l'ignore (simplification)
        if not any(a['message'] == message for a in self.alertes_actives[-5:]):
             self.alertes_actives.append(nouvelle_alerte)
             logging.warning(f"[ALERTE] {nouvelle_alerte['heure']} - {message}")
