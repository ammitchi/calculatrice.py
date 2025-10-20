#!/usr/bin/env python3
# -*- coding: utf-8 -*-

"""
TP 1 — Calculatrice en Python (Première séance)

AZEDDINE AMMITCHI MTA1
"""
import math
# Fonctions de calcul de base
def addition(a: float, b: float) -> float:
    """Retourne la somme de a et b."""
    return a + b

def soustraction(a: float, b: float) -> float:
    """Retourne la différence a - b."""
    return a - b

def multiplication(a: float, b: float) -> float:
    """Retourne le produit a * b."""
    return a * b

def division(a: float, b: float) -> float:
    """Retourne le quotient a / b. Gère la division par zéro."""
    if b == 0:
        # Levée d'une exception pour montrer la gestion d'erreurs
        raise ZeroDivisionError("Division par zéro impossible.")
    return a / b

def puissance (a: float, b:float)-> float:
    """"Retourne la puissance a**b"""
    return a**b

def modulo(a: float, b: float)-> float:
    """"Retourne le modulo a%b . gère la division par zéro."""
    if b == 0:
        # Levée d'une exception pour montrer la gestion d'erreurs
        raise ZeroDivisionError("Division par zéro impossible.")
    return a % b

def racine_carre(a:float)-> float:
    if a<0 :
        print("Erreur:racine carré d'un nombre négatif.")
        return None
    return math.sqrt(a)


# Utilitaire: lecture robuste d'un nombre
def lire_nombre(message: str) -> float:
    """Demande un nombre à l'utilisateur jusqu'à obtenir une saisie valide."""
    while True:
        texte = input(message).strip().replace(",", ".")
        try:
            return float(texte)
        except ValueError:
            print("Saisie invalide. Entrez un nombre (ex: 3, 4.2, -7).")

# Affichage du menu
def afficher_menu() -> None:
    print("\n=== Calculatrice - TP Python (Séance 1) ===")
    print("Choisissez une opération :")
    print("  1) Addition        (+)")
    print("  2) Soustraction    (-)")
    print("  3) Multiplication  (*)")
    print("  4) Division        (/)")
    print("  5) Modulo        (%)")
    print("  6) puissance       (^)")
    print("  7) racine carré  (sqrt)" )
    print("  h) histoire")
    print("  q) Quitter")
    print("  c) calcul en chaine")

    
# Sélection de l'opération à partir du choix utilisateur
def obtenir_operation() -> str:
    """Retourne le symbole d'opération choisi: '+', '-', '*', '/', ou 'q'."""
    choix = input("Votre choix: ").strip().lower()
    if choix in ("1", "+"):
        return "+"
    if choix in ("2", "-"):
        return "-"
    if choix in ("3", "*"):
        return "*"
    if choix in ("4", "/"):
        return "/"
    if choix in ("5","%"):
        return "%"
    if choix in ("6", "^"):
        return "^"
    if choix in ("7", "sqrt"):
        return "sqrt"
    
    if choix in ("h"):
        return "h"
    if choix in ("c"):
        return "c"
    if choix in ("q", "quit", "exit"):
        return "q"
    print("Choix invalide. Réessayez.")
    return ""  # signaler un choix non valide
# Fonction de calcul
def calculer(op, a, b=None):

    operations_binaires = {   # dictionnaire des opérations
        '+': addition,
        '-': soustraction,
        '*': multiplication,
        '/': division,
        '%': modulo,
        '^': puissance
    }

    if op == "sqrt":
        return racine_carre(a)
    elif op in operations_binaires:
        return operations_binaires[op](a, b)
    else:
        print("Opération inconnue.")
        return None
    
    # Calcul en chaine
def calculs_en_chaine():
     print("\n--- Mode calculs en chaîne ---")
     resultat = lire_nombre("Entrez le premier nombre : ")

     while True:
        op = obtenir_operation()
        if op == "q":
            print("Fin du calcul en chaîne.")
            break

        if op == "sqrt":
            resultat = calculer(op, resultat)

        else:
            b = lire_nombre("Entrez le prochain nombre : ")
            resultat = calculer(op, resultat, b)
        

        if resultat is not None:
            print("Résultat actuel :", resultat)


#Affichage de l'historique 
def afficher_historique( historique):
    if not historique:
        print("Aucune opération effectué pour le moment.")
    else:
        print("\n === Historique des opérations===")
        for op in historique:
         print (op )

# déterminer décimale à afficher
def lire_decimales():
    while True:
        try:
            n = int(input("Combien de décimales afficher ? "))
            if n < 0:
                print("Veuillez entrer un nombre positif.")
            else:
                return n
        except ValueError:
            print("Entrée invalide. Entrez un entier positif.")

# tests
def tests():
    print("=== tests rapides===")
    assert addition (2,3)==5
    assert soustraction(6,2)==4
    assert multiplication (3,3)==9
    assert division (15,3)==5
    assert puissance (2,2)==4
    assert racine_carre(25)==5
    assert modulo(4,2)==0
    print("tous les tests sont corrects")

def main() -> None:
    # Boucle principale
    historique = []
    while True:
        afficher_menu()
        op = obtenir_operation()
        if op == "":
            continue  # mauvais choix, on ré-affiche le menu
        if op == "q":
            print("Au revoir.")
            break
        elif op== "h":
            afficher_historique(historique)
            continue
        elif op=="c":
            calculs_en_chaine()
            continue

        elif op=="sqrt":
           a = lire_nombre("Entrez un nombre : ")
           resultat = calculer(op, a)
           n= lire_decimales()
           if resultat is not None:
                print(f"Résultat :, {resultat:.{n}f}")
                historique.append(f"√{a} = {resultat:.{n}f}")
                
        else:

        # Lecture des opérandes
         a = lire_nombre("Entrez le premier nombre: ")
         b = lire_nombre("Entrez le second nombre: ")

        # Calcul + affichage du résultat avec gestion d'erreurs
        try:
            resultat = calculer(op, a, b)
            n= lire_decimales()
            if resultat is not None:
                print(f"Résultat :, {resultat:.{n}f}")
                historique.append(f"{a} {op} {b} = {resultat:.{n}f}")

            
        except ZeroDivisionError as e:
            print(f"Erreur: {e}")
        except Exception as e:
            print(f"Une erreur est survenue: {e}")

        # Option: demander si l'utilisateur veut continuer
        continuer = input("Continuer ? (o/n): ").strip().lower()
        if continuer not in ("o", "oui", "y", "yes", ""):
            print("Au revoir.")
            break



if __name__ == "__main__":
    tests()
    main()