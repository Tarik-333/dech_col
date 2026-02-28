import argparse
import sys
from pathlib import Path

try:
    from src.affectateur import AffectateurBiparti
    from src.io_niveau2 import charger_donnees, sauvegarder_resultat
except ModuleNotFoundError:
    # Supporte l'exécution depuis la racine du projet via `python -m niveau2.main_niveau2`
    from niveau2.src.affectateur import AffectateurBiparti
    from niveau2.src.io_niveau2 import charger_donnees, sauvegarder_resultat


def main() -> int:
    parser = argparse.ArgumentParser(description="Niveau 2 - Affectation Camion ↔ Zone")
    parser.add_argument("--input", required=True, help="Chemin du fichier input_niveau2.json")
    parser.add_argument("--output", required=True, help="Chemin du fichier output_niveau2.json")
    args = parser.parse_args()

    input_path = Path(args.input)
    output_path = Path(args.output)
    
    if not input_path.exists():
        print(f"Erreur: Le fichier d'entrée {input_path} n'existe pas.")
        return 1

    try:
        camions, zones, contraintes = charger_donnees(str(input_path))
        print(f"Chargement réussi : {len(camions)} camions, {len(zones)} zones.")
        
        affectateur = AffectateurBiparti(camions, zones)
        
        print(f"--- 1. Affectation gloutonne ---")
        affectation = affectateur.affectation_gloutonne()
        
        print(f"--- 2. Vérification des contraintes ---")
        if not affectateur.verifier_contraintes(affectation):
            print("Attention : Des contraintes ne sont pas respectées après l'affectation gloutonne.")
            
        print(f"--- 3. Équilibrage des charges ---")
        affectation_equilibree = affectateur.equilibrage_charges(affectation)
        
        print(f"--- 4. Sauvegarde des résultats ---")
        output_path.parent.mkdir(parents=True, exist_ok=True)
        sauvegarder_resultat(str(output_path), affectation_equilibree, camions, zones)
        print(f"OK: sortie écrite dans {output_path}")
        
    except Exception as e:
        print(f"Erreur lors du traitement : {e}")
        import traceback
        traceback.print_exc()
        return 1
        
    return 0


if __name__ == "__main__":
    sys.exit(main())
