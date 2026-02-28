import argparse
import json
from pathlib import Path
from typing import Any, Dict, List

from src.io_niveau1 import construire_graphe_depuis_json


def _arrondir_matrice(mat: List[List[Any]], ndigits: int) -> List[List[Any]]:
    out: List[List[Any]] = []
    for row in mat:
        out.append([None if v is None else round(float(v), ndigits) for v in row])
    return out


def main() -> int:
    parser = argparse.ArgumentParser(description="Niveau 1 - Graphe routier: Dijkstra + matrice distances")
    parser.add_argument("--input", required=True, help="Chemin du fichier input_niveau1.json")
    parser.add_argument("--output", required=True, help="Chemin du fichier output_niveau1.json")
    parser.add_argument("--round", type=int, default=1, dest="ndigits", help="Nb de décimales (default: 1)")
    args = parser.parse_args()

    input_path = Path(args.input)
    output_path = Path(args.output)

    data: Dict[str, Any] = json.loads(input_path.read_text(encoding="utf-8"))
    graphe, depot_id, points_ids = construire_graphe_depuis_json(data)

    matrice = graphe.matrice_distances(unreachable_value=None)
    chemins_calcules = []
    for dest_id in sorted(points_ids):
        dist, chemin = graphe.plus_court_chemin(depot_id, dest_id)
        if dist != float("inf"):
            chemins_calcules.append(
                {
                    "depart": depot_id,
                    "arrivee": dest_id,
                    "distance": round(dist, args.ndigits),
                    "chemin": chemin,
                }
            )

    output_data = {
        "matrice_distances": _arrondir_matrice(matrice, args.ndigits),
        "chemins_calcules": chemins_calcules,
    }

    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(output_data, ensure_ascii=False, indent=4), encoding="utf-8")
    print(f"OK: sortie écrite dans {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())


