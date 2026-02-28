from typing import List, Tuple

class Zone:
    def __init__(self, id_zone: int, points: List[int], volume_estime: float, centre_x: float, centre_y: float):
        self.id = id_zone
        self.points = points                # IDs des points
        self.volume_estime = volume_estime  # en kg
        self.centre = (centre_x, centre_y)  # Tuple (x,y)
        
    def __str__(self):
        return f"Zone {self.id} (Vol:{self.volume_estime}kg, Points:{len(self.points)})"
