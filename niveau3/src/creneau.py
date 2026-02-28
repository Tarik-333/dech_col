from datetime import datetime, timedelta

class CreneauHoraire:
    def __init__(self, id_creneau: int, debut: str, fin: str, jour: str, cout_congestion: float = 1.0):
        self.id = id_creneau
        self.debut = datetime.strptime(debut, "%H:%M")
        self.fin = datetime.strptime(fin, "%H:%M")
        self.jour = jour
        self.cout_congestion = cout_congestion  # 1.0 - 2.0

    def duree(self) -> float:
        """Retourne la duree en heures"""
        delta = self.fin - self.debut
        return delta.total_seconds() / 3600.0

    def chevauche(self, autre_creneau) -> bool:
        """Verifie si deux créneaux se chevauchent strictement le meme jour"""
        if self.jour != autre_creneau.jour:
            return False
            
        # Chevauchement exclusif : un créneau finissant à 10h ne chevauche pas un créneau commençant à 10h
        return max(self.debut, autre_creneau.debut) < min(self.fin, autre_creneau.fin)
