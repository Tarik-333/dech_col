from commun.outils_math import distance_euclidienne

class PointCollecte:
    def __init__(self, id_point: int, x: float, y: float, nom: str = ""):
        self.id = id_point      # Identifiant unique
        self.x = x              # Coordonnee X
        self.y = y              # Coordonnee Y
        self.nom = nom          # Nom du point (optionnel)

    def distance_vers(self, autre_point) -> float:
        """Calcule la distance euclidienne vers un autre point"""
        return distance_euclidienne(self.x, self.y, autre_point.x, autre_point.y)

    def __str__(self):
        return f"Point {self.id} ({self.nom}) [{self.x}, {self.y}]"
    
    def __repr__(self):
        return self.__str__()
