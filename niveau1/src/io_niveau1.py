from __future__ import annotations

from typing import Any, Dict, List, Tuple

from .graphe_routier import GrapheRoutier
from .point_collecte import PointCollecte


def construire_graphe_depuis_json(data: Dict[str, Any]) -> Tuple[GrapheRoutier, int, List[int]]:
    """
    Construit un `GrapheRoutier` depuis le format `input_niveau1.json`.

    Retourne: (graphe, depot_id, ids_points_collecte)
    """
    graphe = GrapheRoutier()

    depot_data = data["depot"]
    depot = PointCollecte(
        id=int(depot_data["id"]),
        x=float(depot_data["x"]),
        y=float(depot_data["y"]),
        nom=str(depot_data.get("nom", "")),
    )
    graphe.ajouter_sommet(depot)

    points_ids: List[int] = []
    for pt in data.get("points_collecte", []):
        p = PointCollecte(
            id=int(pt["id"]),
            x=float(pt["x"]),
            y=float(pt["y"]),
            nom=str(pt.get("nom", "")),
        )
        graphe.ajouter_sommet(p)
        points_ids.append(p.id)

    for conn in data.get("connexions", []):
        id1 = int(conn["depart"])
        id2 = int(conn["arrivee"])
        dist = conn.get("distance", None)
        dist_f = None if dist is None else float(dist)
        graphe.ajouter_arete(id1, id2, dist_f, bidirectionnel=True)

    return graphe, depot.id, points_ids


