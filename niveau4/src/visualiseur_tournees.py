import networkx as nx
import matplotlib.pyplot as plt
from typing import List
from niveau1.src.graphe_routier import GrapheRoutier
from niveau4.src.tournee import Tournee

class VisualiseurTournees:
    def __init__(self, graphe: GrapheRoutier):
        self.graphe = graphe
        # Couleurs pour différencier les camions
        self.couleurs_camions = ['blue', 'green', 'orange', 'purple', 'brown', 'pink', 'cyan']

    def generer_carte(self, tournees: List[Tournee], titre="Cartographie des Tournées"):
        """Génère une figure matplotlib avec les tournées dessinées"""
        fig, ax = plt.subplots(figsize=(12, 8))
        G = nx.Graph()
        pos = {}
        labels = {}

        # 1. Préparer les nœuds de base
        for p_id, p in self.graphe.sommets.items():
            G.add_node(p_id)
            pos[p_id] = (p.x, p.y)
            labels[p_id] = str(p_id)
            
        # Dessiner le fond (réseau gris clair)
        edge_list_fond = list(self.graphe.aretes.keys())
        nx.draw_networkx_edges(G, pos, edgelist=edge_list_fond, edge_color='lightgray', alpha=0.5, ax=ax)
        
        # Dessiner les points (rouge = dépôt (0), gris = autres)
        node_colors = ['red' if node == 0 else 'lightgray' for node in G.nodes()]
        nx.draw_networkx_nodes(G, pos, node_color=node_colors, node_size=300, ax=ax)
        nx.draw_networkx_labels(G, pos, labels, font_size=8, ax=ax)

        # 2. Dessiner les tournées par-dessus avec des couleurs différentes
        for idx, tournee in enumerate(tournees):
            couleur = self.couleurs_camions[idx % len(self.couleurs_camions)]
            
            # Créer la liste des arêtes pour cette tournée
            edges_tournee = []
            if len(tournee.points) > 1:
                for i in range(len(tournee.points) - 1):
                    edges_tournee.append((tournee.points[i], tournee.points[i+1]))
                    
            # Dessiner ces arêtes spécifiquement
            if edges_tournee:
                 nx.draw_networkx_edges(G, pos, edgelist=edges_tournee, 
                                        edge_color=couleur, width=2.5, arrows=True,
                                        arrowstyle='-|>', arrowsize=15, ax=ax,
                                        label=f"Camion {tournee.camion_id}")
                 
                 # Mettre en évidence les points visités par ce camion
                 points_visites = [p for p in tournee.points if p != 0] # exclure le dépôt
                 nx.draw_networkx_nodes(G, pos, nodelist=points_visites, 
                                        node_color=couleur, node_size=400, ax=ax)

        ax.set_title(titre)
        ax.set_axis_off()
        # Ajouter une légende personnalisée si matplotlib le permet bien avec networkx, sinon manuel
        import matplotlib.lines as mlines
        legend_handles = [mlines.Line2D([], [], color='red', marker='o', linestyle='None', markersize=10, label='Dépôt')]
        for idx, t in enumerate(tournees):
             c = self.couleurs_camions[idx % len(self.couleurs_camions)]
             legend_handles.append(mlines.Line2D([], [], color=c, lw=2, label=f'Camion {t.camion_id}'))
             
        ax.legend(handles=legend_handles, loc='best')

        return fig

    def generer_gantt(self, tournees: List[Tournee]):
         """Génère un diagramme de Gantt simplifié (simulation textuelle pour l'instant)"""
         pass # Dans Streamlit, on utilisera Plotly.Express.timeline à la place, c'est plus interactif.
