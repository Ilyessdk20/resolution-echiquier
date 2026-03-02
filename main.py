"""
Programme principal - Hopcroft-Karp pour le pavage d'échiquier mutilé
Master 1 - Modélisation, Graphes et Algorithmes
"""

import sys
from src.echiquier import lire_echiquier, creer_graphe_depuis_echiquier, sauvegarder_solution
from src.algorithme import hopcroft_karp


def main():
    """Programme principal"""
    
    if len(sys.argv) < 2:
        print("Usage: python main.py <fichier_echiquier>")
        sys.exit(1)
    
    fichier_entree = sys.argv[1]
    
    try:
        # Lire l'échiquier
        echiquier, n = lire_echiquier(fichier_entree)
        
        # Créer le graphe biparti
        G = creer_graphe_depuis_echiquier(echiquier, n)
        
        # Calculer le couplage maximal
        M = hopcroft_karp(G)
        
        # Vérifier si le couplage est parfait
        nb_sommets = len(G.get_sommets())
        nb_aretes_couplage = len(M)
        est_parfait = (2 * nb_aretes_couplage == nb_sommets)
        
        print(est_parfait)
        
        # Si pavage possible, sauvegarder la solution
        if est_parfait:
            nom_sortie = fichier_entree.replace('.txt', '_solution.txt')
            sauvegarder_solution(echiquier, n, M, nom_sortie)
            print(f"Solution sauvegardée dans {nom_sortie}")
    
    except FileNotFoundError:
        print(f"Erreur : Le fichier '{fichier_entree}' n'existe pas.")
        sys.exit(1)
    except Exception as e:
        print(f"Erreur : {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
