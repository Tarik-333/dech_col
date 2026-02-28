# Système d'Optimisation des Tournées de Collecte

## 📝 Présentation

Ce projet répond intégralement au cahier des charges "Système d'Optimisation des Tournées de Collecte".
L'application est divisée en **5 niveaux d'optimisation**, accessibles via un **Dashboard Interactif (Interface Graphique Web)**.

1. **Niveau 1 : Réseau Routier** (Plus Court Chemin avec Dijkstra)
2. **Niveau 2 : Affectation Camion ↔ Zone** (Algorithme Glouton sous contraintes)
3. **Niveau 3 : Modèle Temporel** (Planification par créneaux)
4. **Niveau 4 : VRP Enrichi** (Algorithmes Plus Proche Voisin & 2-Opt)
5. **Niveau 5 : Système Dynamique** (Capteurs IoT simulés en temps réel)

## 🚀 Comment lancer le projet ?

Pour lancer l'interface graphique (Dashboard), aucun niveau avancé en Python n'est requis. Nous avons inclus des scripts d'automatisation.

### Sous Windows (Recommandé) :
Double-cliquez simplement sur le fichier `run.bat` inclus à la racine du dossier.
Cela va automatiquement installer les dépendances nécessaires et ouvrir l'interface dans votre navigateur web.

### Sous Mac / Linux :
Ouvrez un terminal dans le dossier du projet et exécutez le script `.sh` :
```bash
bash run.sh
```

### Alternative manuelle (Si les scripts ne fonctionnent pas) :
Ouvrez un terminal dans le dossier courant et tapez :
```bash
pip install -r requirements.txt
python -m streamlit run app.py
```

## 📐 Architecture du Projet

Le code source est disponible dans les répertoires `niveau1/`, `niveau2/`, etc. 
Le dossier `commun/` regroupe les outils génériques pour éviter la duplication de code selon la consigne 7.4 du cahier des charges.

*Développé avec Python et Streamlit.*
