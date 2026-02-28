import datetime

class CreneauHoraire:
    def __init__(self, id_creneau: int, debut: str, fin: str, jour: str, cout_congestion: float = 1.0):
        self.id = id_creneau
        self.debut = datetime.datetime.strptime(debut, "%H:%M")
        self.fin = datetime.datetime.strptime(fin, "%H:%M")
        self.jour = jour
        self.cout_congestion = cout_congestion  # 1.0 = normal, >1.0 = congestion (ex: 2.0 = double de temps)

    def duree(self) -> float:
        """Retourne duree en heures"""
        diff = self.fin - self.debut
        return diff.total_seconds() / 3600.0

    def chevauche(self, autre_creneau) -> bool:
        """Verifie si ce créneau chevauche un autre créneau dans le même jour"""
        if self.jour != autre_creneau.jour:
            return False
            
        # [self.debut, self.fin] et [autre.debut, autre.fin]
        # Ne chevauche pas si A finit avant B ou A commence après B
        return not (self.fin <= autre_creneau.debut or self.debut >= autre_creneau.fin)

    def __str__(self):
        return f"{self.jour.capitalize()} {self.debut.strftime('%H:%M')}-{self.fin.strftime('%H:%M')}"
