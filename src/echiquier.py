"""
Module pour la lecture et sauvegarde des échiquiers
"""

from typing import List, Tuple, Set
from src.graphe import GrapheBiparti


def lire_echiquier(nom_fichier: str) -> Tuple[List[List[str]], int]:
    """
    Lit un échiquier mutilé depuis un fichier
    
    Args:
        nom_fichier: Chemin du fichier contenant l'échiquier
    
    Returns:
        (echiquier, taille) où echiquier[i][j] contient 'N', 'B' ou 'X'
    """
    with open(nom_fichier, 'r') as f:
        n = int(f.readline().strip())
        echiquier = []
        for _ in range(n):
            ligne = f.readline().strip().split()
            echiquier.append(ligne)
    return echiquier, n


def creer_graphe_depuis_echiquier(echiquier: List[List[str]], n: int) -> GrapheBiparti:
    """
    Crée un graphe biparti à partir d'un échiquier mutilé
    
    Les sommets noirs (cases noires) vont dans N
    Les sommets blancs (cases blanches) vont dans B
    
    Args:
        echiquier: Matrice représentant l'échiquier
        n: Taille de l'échiquier (n x n)
    
    Returns:
        GrapheBiparti représentant l'échiquier
    """
    G = GrapheBiparti()
    
    # Créer les sommets (identifier chaque case par ses coordonnées (i,j))
    for i in range(n):
        for j in range(n):
            if echiquier[i][j] != 'X':
                sommet = (i, j)
                if echiquier[i][j] == 'N':
                    G.ajouter_sommet_N(sommet)
                else:  # 'B'
                    G.ajouter_sommet_B(sommet)
    
    # Créer les arêtes (cases voisines)
    directions = [(0, 1), (1, 0), (0, -1), (-1, 0)]  # droite, bas, gauche, haut
    for i in range(n):
        for j in range(n):
            if echiquier[i][j] != 'X':
                for di, dj in directions:
                    ni, nj = i + di, j + dj
                    if 0 <= ni < n and 0 <= nj < n and echiquier[ni][nj] != 'X':
                        # Ajouter l'arête seulement une fois
                        if (i, j) < (ni, nj):
                            G.ajouter_arete((i, j), (ni, nj))
    
    return G


def sauvegarder_solution(echiquier: List[List[str]], n: int, M: Set[Tuple], nom_fichier: str):
    """
    Sauvegarde la solution avec les dominos numérotés
    
    Args:
        echiquier: Matrice originale de l'échiquier
        n: Taille de l'échiquier
        M: Ensemble des arêtes du couplage (les dominos)
        nom_fichier: Chemin où sauvegarder la solution
    """
    # Créer une grille de numéros de dominos
    grille = [['X' if echiquier[i][j] == 'X' else 0 for j in range(n)] for i in range(n)]
    
    numero_domino = 1
    for u, v in M:
        i1, j1 = u
        i2, j2 = v
        grille[i1][j1] = numero_domino
        grille[i2][j2] = numero_domino
        numero_domino += 1
    
    # Écrire dans le fichier
    with open(nom_fichier, 'w') as f:
        for i in range(n):
            ligne = ' '.join(str(grille[i][j]) for j in range(n))
            f.write(ligne + '\n')
