import json
import os
from typing import Dict, Any

def charger_json(chemin_fichier: str) -> Dict[str, Any]:
    """
    Charge et retourne le contenu d'un fichier JSON.
    """
    if not os.path.exists(chemin_fichier):
        raise FileNotFoundError(f"Le fichier introuvable : {chemin_fichier}")
    
    with open(chemin_fichier, 'r', encoding='utf-8') as f:
        return json.load(f)

def sauvegarder_json(donnees: Dict[str, Any], chemin_fichier: str) -> None:
    """
    Sauvegarde un dictionnaire en format JSON dans le fichier spécifié.
    """
    # Créer le répertoire parent si nécessaire
    repertoire_parent = os.path.dirname(chemin_fichier)
    if repertoire_parent and not os.path.exists(repertoire_parent):
        os.makedirs(repertoire_parent)
        
    with open(chemin_fichier, 'w', encoding='utf-8') as f:
        json.dump(donnees, f, indent=4, ensure_ascii=False)
