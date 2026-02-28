import random

class CapteurIoT:
    def __init__(self, point_id: int, taux_remplissage: float = 0.0):
        self.point_id = point_id
        self.taux_remplissage = taux_remplissage
        self.historique = [] # [(timestamp, niveau)]
        self.seuil_alerte = 80.0

    def lire_niveau(self) -> float:
        """Simule lecture capteur (aleatoire + tendance)"""
        # On simule un petit ajout de déchet aléatoire entre 0 et 5%
        ajout = random.uniform(0, 5.0)
        self.taux_remplissage = min(100.0, self.taux_remplissage + ajout)
        return round(self.taux_remplissage, 2)

    def detecter_urgence(self) -> bool:
        """Detecte si besoin collecte urgente"""
        return self.taux_remplissage >= self.seuil_alerte

    def estimer_taux_remplissage(self, heures: int) -> float:
        """Predit niveau futur par regression lineaire basique (estimation)"""
        if not self.historique or len(self.historique) < 2:
             return min(100.0, self.taux_remplissage + (heures * 2.5)) # +2.5% par heure estimé par defaut
             
        # Simple moyenne d'augmentation horaire
        prem_t, prem_n = self.historique[0]
        der_t, der_n = self.historique[-1]
        
        if der_t == prem_t: return self.taux_remplissage
        
        tx_horaire = (der_n - prem_n) / ((der_t - prem_t) / 3600.0) # en %/h
        futur = self.taux_remplissage + (tx_horaire * heures)
        return min(100.0, max(0.0, round(futur, 2)))
