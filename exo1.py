

# Liste de tuples : (matricule, prénom, nom, note, coefficient)  
students = [
    (1000, "JOHN", "DOE", 14, 5),
    (2000, "BOB", "CARLTON", 7, 1),
    (3000, "RAYANE", "SMITH", 13, 3),
]


# Définition d'une fonction avec paramètre typé et valeur de retour 
def B(note: float) -> bool:
    # Un étudiant est admis si sa note est >= 10 
    # Une comparaison retourne directement un booléen 
    return note >= 10


def A(students: list) -> list:
    # Liste qui contiendra les résultats JSON 
    resultats = []
    # Boucle for avec dépaquetage de tuple 
    for mat, prenom, nom, note, coef in students:
        # Appel de la fonction B
        admis = B(float(note))
        # Condition if/else 
        if admis:
            resultat = "ADMIS"
        else:
            resultat = "AJOURNE"
        # Ajout d'un dictionnaire (objet JSON) à la liste 
        resultats.append({"mat": mat, "result": resultat})
    # Aucun print ici, on retourne le JSON 
    return resultats


def C():
    # Parcours des étudiants et appel de B pour chacun 
    for mat, prenom, nom, note, coef in students:
        # Affichage avec print() et f-string
        print(f"{mat}: {'ADMIS' if B(float(note)) else 'AJOURNE'}")


# Point d'entrée du script 
if __name__ == "__main__":
    print(A(students))  # affiche le JSON retourné par A
    C()                 # affiche : 1000: ADMIS / 2000: AJOURNE / 3000: ADMIS