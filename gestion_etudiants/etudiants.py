# Module etudiants : gestion des étudiants

FILIERES = ("GELO", "SRT", "DevWeb")

liste_etudiants = [
    {"matricule": "ETU001", "nom": "DIOP", "prenom": "Ali", "age": 20, "filiere": "GELO"},
    {"matricule": "ETU002", "nom": "SARR", "prenom": "Fatou", "age": 19, "filiere": "SRT",
     "notes": {"Python": 17, "Mathématiques": 18, "Anglais": 16}, "moyenne": (17 + 18 + 16) / 3},
    {"matricule": "ETU003", "nom": "FALL", "prenom": "Moussa", "age": 22, "filiere": "DevWeb",
     "notes": {"Python": 6, "Mathématiques": 8, "Anglais": 9}, "moyenne": (6 + 8 + 9) / 3}
]


def rechercher_etudiant(matricule):
    for e in liste_etudiants:
        if e["matricule"] == matricule:
            return e
    return False


def ajouter_etudiant():
    print("=== ENREGISTREMENT D'UN ETUDIANT ===")
    print("Filières disponibles :")
    for fil in FILIERES:
        print("-", fil)
    print("Nombre de filières :", len(FILIERES))
    matricule = input("Matricule : ")
    nom = input("Nom : ")
    prenom = input("Prénom : ")
    age = int(input("Age : "))
    filiere = input("Filière : ")

    if age < 16:
        print("Erreur : l'âge doit être supérieur ou égal à 16 ans.")
    elif filiere not in FILIERES:
        print("Erreur : filière inconnue. Choisissez parmi GELO, SRT ou DevWeb.")
    elif rechercher_etudiant(matricule) != False:
        print("Erreur : ce matricule existe déjà.")
    else:
        etudiant = {
            "matricule": matricule,
            "nom": nom,
            "prenom": prenom,
            "age": age,
            "filiere": filiere
        }
        liste_etudiants.append(etudiant)
        print("Etudiant enregistré avec succès !")
        print()
        print("===== RESUME =====")
        print("Matricule :", etudiant["matricule"])
        print("Nom       :", etudiant["nom"])
        print("Prénom    :", etudiant["prenom"])
        print("Age       :", etudiant["age"], "ans")
        print("Filière   :", etudiant["filiere"])
        print("==================")


def afficher_etudiants():
    print("Liste des étudiants :")
    for e in liste_etudiants:
        print(e["matricule"], e["nom"], e["prenom"], e["age"], e["filiere"])
    print("Nombre total d'étudiants :", len(liste_etudiants))