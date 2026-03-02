"""
Module pour la représentation des graphes
"""

from collections import defaultdict
from typing import Set, Tuple


class GrapheBiparti:
    """Représentation d'un graphe biparti avec listes d'adjacence"""
    
    def __init__(self):
        self.N = set()  # Sommets noirs
        self.B = set()  # Sommets blancs
        self.adj = defaultdict(list)  # Liste d'adjacence
    
    def ajouter_sommet_N(self, sommet):
        """Ajoute un sommet à l'ensemble N"""
        self.N.add(sommet)
    
    def ajouter_sommet_B(self, sommet):
        """Ajoute un sommet à l'ensemble B"""
        self.B.add(sommet)
    
    def ajouter_arete(self, u, v):
        """Ajoute une arête entre u et v"""
        self.adj[u].append(v)
        self.adj[v].append(u)
    
    def get_sommets(self):
        """Retourne tous les sommets"""
        return self.N | self.B


class GrapheOriente:
    """Représentation d'un graphe orienté avec listes d'adjacence"""
    
    def __init__(self):
        self.sommets = set()
        self.adj = defaultdict(list)  # Liste des successeurs
    
    def ajouter_sommet(self, sommet):
        """Ajoute un sommet"""
        self.sommets.add(sommet)
    
    def ajouter_arc(self, u, v):
        """Ajoute un arc de u vers v"""
        self.adj[u].append(v)
        self.sommets.add(u)
        self.sommets.add(v)
