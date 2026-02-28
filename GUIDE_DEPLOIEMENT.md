# Guide de Déploiement en Ligne (Streamlit Cloud & GitHub)

Puisque le professeur souhaite éviter toute installation en local sur sa machine, la meilleure solution (et la plus professionnelle) est d'héberger votre application gratuitement sur internet. 

Le professeur n'aura qu'à cliquer sur un lien URL !

Voici comment faire cela en 5 étapes simples, qui prendront moins de 10 minutes :

## Étape 1 : Créer un compte GitHub
1. Allez sur [github.com](https://github.com/) et créez un compte gratuit si vous n'en avez pas déjà un. (GitHub est la plateforme standard pour héberger du code).

## Étape 2 : Publier votre code (Créer le "Repo")
1. Sur la page d'accueil de GitHub, cliquez sur le bouton vert **"New"** pour créer un nouveau *Repository* (dépôt).
2. Donnez-lui un nom (par exemple : `Projet-FM-Collecte-Dechets`).
3. Laissez-le en **Public**.
4. Ne cochez aucune autre case et cliquez sur **Create repository**.
5. Vous verrez maintenant une page avec des instructions. Cherchez le petit lien cliquable en bleu intitulé **"uploading an existing file"** (tout en haut, sous "Quick setup").
6. Faites un "glisser-déposer" de TOUS les fichiers et dossiers de votre ordinateur (dossier `projet_collecte_dechets`) dans cette page web GitHub.
   *Assurez-vous de bien importer `app.py`, `requirements.txt` et les dossiers `commun`, `niveau1`, etc.*
7. Cliquez sur **Commit changes** en bas de page.

Félicitations, votre code est sur internet !

## Étape 3 : S'inscrire sur Streamlit Cloud
1. Allez sur le site officiel : [share.streamlit.io](https://share.streamlit.io/)
2. Cliquez sur **"Continue with GitHub"** (Ceci lie votre compte Streamlit à votre compte GitHub).
3. Connectez-vous et autorisez Streamlit.

## Étape 4 : Déployer l'application
1. Sur la page principale de Streamlit Cloud, cliquez sur le bouton en haut à droite : **"New app"**.
2. Une page de configuration apparaît :
   - **Repository** : Choisissez le nom de votre repo (ex: `Projet-FM-Collecte-Dechets`).
   - **Branch** : Laissez sur `main` (ou `master`).
   - **Main file path** : Écrivez `app.py`.
3. Cliquez sur **Deploy**.

## Étape 5 : Profiter de la magie
Streamlit va maintenant "construire" votre application. Vous verrez un petit terminal sur la droite s'animer (c'est le serveur qui installe vos librairies). Cela peut prendre 2 à 3 minutes la première fois.

Une fois terminé, votre application s'affichera à l'écran ! 

**Il ne vous reste plus qu'à copier l'URL dans la barre d'adresse de votre navigateur et la coller directement dans votre rapport final ou votre email pour le professeur !**

### Comment gérer plus de 5 points de collecte (Question du prof) ?
J'ai mis à jour le code du "Niveau 4 (VRP)" dans l'application pour qu'il inclut par défaut **12 points de collecte** au lieu de 5. L'algorithme que j'ai codé (le "+ Proche Voisin" et le "2-opt") n'est absolument pas limité par la taille des données, il va optimiser automatiquement les parcours, qu'il y ait 5, 15, ou 50 points dans la ville ! Vous pourrez le montrer visuellement en direct sur l'interface.
