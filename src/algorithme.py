"""
Module implémentant l'algorithme de Hopcroft-Karp
"""

from collections import deque
from typing import Set, List, Tuple, Dict
from src.graphe import GrapheBiparti, GrapheOriente


def construire_GM(G: GrapheBiparti, M: Set[Tuple]) -> GrapheOriente:
    """
    Question 4: Construit le graphe orienté GM à partir de G et du couplage M
    
    - Arêtes {x,y} avec x∈N, y∈B, {x,y}∉M : orientées (x,y)
    - Arêtes {x,y} avec x∈N, y∈B, {x,y}∈M : orientées (y,x)
    """
    GM = GrapheOriente()
    
    # Ajouter tous les sommets
    for sommet in G.get_sommets():
        GM.ajouter_sommet(sommet)
    
    # Orienter les arêtes
    for u in G.adj:
        for v in G.adj[u]:
            arete = tuple(sorted([u, v]))
            
            # Identifier qui est dans N et qui est dans B
            if u in G.N and v in G.B:
                x, y = u, v
            elif v in G.N and u in G.B:
                x, y = v, u
            else:
                continue
            
            # Orienter selon l'appartenance à M
            if arete in M:
                GM.ajouter_arc(y, x)  # Arête du couplage: B -> N
            else:
                GM.ajouter_arc(x, y)  # Arête hors couplage: N -> B
    
    return GM


def construire_niveaux(GM: GrapheOriente, N: Set, B: Set, M: Set[Tuple]) -> Tuple[GrapheOriente, int, Dict]:
    """
    Question 5: Construit le graphe des niveaux H et calcule k
    
    Parcours en largeur depuis les sommets libres de N
    k = plus petite distance vers un sommet libre de B
    """
    H = GrapheOriente()
    niveaux = {}  # sommet -> niveau
    
    # Trouver les sommets libres
    sommets_couples = set()
    for u, v in M:
        sommets_couples.add(u)
        sommets_couples.add(v)
    
    libres_N = N - sommets_couples
    libres_B = B - sommets_couples
    
    if not libres_N:
        return H, -1, niveaux
    
    # BFS depuis les sommets libres de N
    queue = deque()
    for sommet in libres_N:
        niveaux[sommet] = 0
        queue.append(sommet)
        H.ajouter_sommet(sommet)
    
    k = -1
    trouve_libre_B = False
    
    while queue and not trouve_libre_B:
        u = queue.popleft()
        niveau_u = niveaux[u]
        
        for v in GM.adj[u]:
            if v not in niveaux:
                niveaux[v] = niveau_u + 1
                H.ajouter_sommet(v)
                queue.append(v)
                
                # Vérifier si on atteint un sommet libre de B
                if v in libres_B:
                    if k == -1:
                        k = niveaux[v]
                        trouve_libre_B = True
            
            # Ajouter l'arc si le niveau est consécutif
            if v in niveaux and niveaux[v] == niveau_u + 1:
                H.ajouter_arc(u, v)
    
    # Supprimer les sommets au-delà du niveau k
    if k != -1:
        sommets_a_supprimer = [s for s in niveaux if niveaux[s] > k]
        for s in sommets_a_supprimer:
            del niveaux[s]
            H.sommets.discard(s)
            if s in H.adj:
                del H.adj[s]
        
        # Nettoyer les arcs
        for u in list(H.adj.keys()):
            H.adj[u] = [v for v in H.adj[u] if v in H.sommets]
    
    return H, k, niveaux


def renverser(H: GrapheOriente) -> GrapheOriente:
    """
    Question 6: Calcule le graphe transposé HT
    
    Inverse l'orientation de tous les arcs
    """
    HT = GrapheOriente()
    
    # Copier les sommets
    for sommet in H.sommets:
        HT.ajouter_sommet(sommet)
    
    # Inverser les arcs
    for u in H.adj:
        for v in H.adj[u]:
            HT.ajouter_arc(v, u)
    
    return HT


def chemins_augmentants(HT: GrapheOriente, niveaux: Dict, libres_k: Set, libres_0: Set) -> List[List]:
    """
    Question 7: Calcule l'ensemble P de chemins augmentants
    
    DFS depuis chaque sommet libre du niveau k vers un sommet libre du niveau 0
    Les chemins sont disjoints en sommets
    """
    chemins = []
    sommets_utilises = set()
    
    def dfs(u, chemin):
        """DFS pour trouver un chemin augmentant"""
        if u in libres_0 and niveaux[u] == 0:
            return True
        
        for v in HT.adj[u]:
            if v not in sommets_utilises and niveaux[v] == niveaux[u] - 1:
                chemin.append(v)
                sommets_utilises.add(v)
                
                if dfs(v, chemin):
                    return True
                
                chemin.pop()
                sommets_utilises.discard(v)
        
        return False
    
    for sommet_k in libres_k:
        if sommet_k not in sommets_utilises:
            chemin = [sommet_k]
            sommets_utilises.add(sommet_k)
            
            if dfs(sommet_k, chemin):
                chemins.append(chemin)
    
    return chemins


def hopcroft_karp(G: GrapheBiparti) -> Set[Tuple]:
    """
    Question 8: Implémentation de l'algorithme de Hopcroft-Karp
    
    Retourne un couplage maximal (parfait si possible)
    """
    M = set()
    
    while True:
        # Construire GM
        GM = construire_GM(G, M)
        
        # Construire les niveaux
        H, k, niveaux = construire_niveaux(GM, G.N, G.B, M)
        
        # Si k == -1, pas de chemin augmentant
        if k == -1:
            break
        
        # Transposer H
        HT = renverser(H)
        
        # Trouver les sommets libres
        sommets_couples = set()
        for u, v in M:
            sommets_couples.add(u)
            sommets_couples.add(v)
        
        libres_N = G.N - sommets_couples
        libres_B = G.B - sommets_couples
        
        # Sommets libres aux niveaux 0 et k
        libres_0 = {s for s in libres_N if s in niveaux and niveaux[s] == 0}
        libres_k = {s for s in libres_B if s in niveaux and niveaux[s] == k}
        
        # Trouver les chemins augmentants
        P = chemins_augmentants(HT, niveaux, libres_k, libres_0)
        
        if not P:
            break
        
        # Mettre à jour M avec la différence symétrique
        for chemin in P:
            # Parcourir le chemin et alterner
            for i in range(len(chemin) - 1):
                u, v = chemin[i], chemin[i + 1]
                arete = tuple(sorted([u, v]))
                
                if arete in M:
                    M.remove(arete)
                else:
                    M.add(arete)
    
    return M
