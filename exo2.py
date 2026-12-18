# -*- coding: utf-8 -*-
# TP 6 - Exercice 2 : gestion de comptes bancaires
# NB : remplacer "slide XX" par le numéro de slide réel de votre cours.

# Chaque compte est un dictionnaire {"nom", "solde"} -> slide XX (dictionnaires)
# Liste de comptes C -> slide XX (listes)
C = [
    {"nom": "compte1", "solde": 3000},
    {"nom": "compte2", "solde": 500},
    {"nom": "compte3", "solde": 1000},
]


def deposer(c: dict, somme: float) -> dict:
    # Validation du montant -> slide XX (conditions)
    if not isinstance(somme, (int, float)) or somme <= 0:
        return {"erreur": "Montant invalide"}
    # Modification d'une valeur de dictionnaire -> slide XX (dictionnaires)
    c["solde"] += somme
    # Retour d'un objet JSON -> slide XX (return)
    return {"compte": c["nom"], "solde": c["solde"]}


def retirer(c: dict, somme: float) -> dict:
    # Validation : montant positif -> slide XX (conditions)
    if not isinstance(somme, (int, float)) or somme <= 0:
        return {"erreur": "Montant invalide"}
    # Validation : solde suffisant -> slide XX (conditions)
    if somme > c["solde"]:
        return {"erreur": "Solde insuffisant"}
    c["solde"] -= somme
    return {"compte": c["nom"], "solde": c["solde"]}


def afficher(c: list) -> dict:
    # Somme des soldes avec une compréhension de liste -> slide XX (compréhensions / sum)
    total = sum([compte["solde"] for compte in c])
    return {"total": total}


def filtre1000(c: list) -> list:
    # Filtrage des comptes avec solde >= 1000 -> slide XX (compréhensions de liste / filtres)
    return [{"compte": compte["nom"], "solde": compte["solde"]}
            for compte in c if compte["solde"] >= 1000]


def trier(c: list) -> list:
    # Tri décroissant par solde : sorted + lambda -> slide XX (tri / fonctions lambda)
    tries = sorted(c, key=lambda compte: compte["solde"], reverse=True)
    return [{"compte": compte["nom"], "solde": compte["solde"]} for compte in tries]


# Point d'entrée du script -> slide XX (modules / __main__)
if __name__ == "__main__":
    print(deposer(C[0], 500))   # {'compte': 'compte1', 'solde': 3500}
    print(retirer(C[1], 200))   # {'compte': 'compte2', 'solde': 300}
    print(retirer(C[1], 9999))  # {'erreur': 'Solde insuffisant'}
    print(afficher(C))          # {'total': 4800}
    print(filtre1000(C))        # comptes avec solde >= 1000
    print(trier(C))             # comptes triés par solde décroissant