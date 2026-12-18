# Projet fil rouge Python - Gestion des étudiants

# ===== Données de départ =====
FILIERES = ("GELO", "SRT", "DevWeb")

etudiants = [
    {"matricule": "ETU001", "nom": "DIOP", "prenom": "Ali", "age": 20, "filiere": "GELO"},
    {"matricule": "ETU002", "nom": "SARR", "prenom": "Fatou", "age": 19, "filiere": "SRT",
     "notes": {"Python": 17, "Mathématiques": 18, "Anglais": 16}, "moyenne": (17 + 18 + 16) / 3},
    {"matricule": "ETU003", "nom": "FALL", "prenom": "Moussa", "age": 22, "filiere": "DevWeb",
     "notes": {"Python": 6, "Mathématiques": 8, "Anglais": 9}, "moyenne": (6 + 8 + 9) / 3}
]


# ===== Fonctions =====
def afficher_menu():
    print("========================================")
    print("       GESTION DES ETUDIANTS")
    print("========================================")
    print("1. Ajouter un étudiant")
    print("2. Afficher les étudiants")
    print("3. Rechercher un étudiant")
    print("4. Enregistrer les notes")
    print("5. Afficher le bulletin d'un étudiant")
    print("6. Afficher les statistiques")
    print("7. Quitter")
    print("========================================")


def rechercher_etudiant(matricule):
    for e in etudiants:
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
        etudiants.append(etudiant)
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
    for e in etudiants:
        print(e["matricule"], e["nom"], e["prenom"], e["age"], e["filiere"])
    print("Nombre total d'étudiants :", len(etudiants))


def calculer_moyenne(notes):
    return (notes["Python"] + notes["Mathématiques"] + notes["Anglais"]) / 3


def saisir_notes():
    matricule = input("Matricule de l'étudiant : ")
    etudiant = rechercher_etudiant(matricule)
    if etudiant == False:
        print("Aucun étudiant avec ce matricule.")
    else:
        note_python = float(input("Note de Python : "))
        note_maths = float(input("Note de Mathématiques : "))
        note_anglais = float(input("Note d'Anglais : "))
        if note_python >= 0 and note_python <= 20 and note_maths >= 0 and note_maths <= 20 and note_anglais >= 0 and note_anglais <= 20:
            notes = {
                "Python": note_python,
                "Mathématiques": note_maths,
                "Anglais": note_anglais
            }
            etudiant["notes"] = notes
            etudiant["moyenne"] = calculer_moyenne(notes)
            print("Notes enregistrées. Moyenne :", round(etudiant["moyenne"], 2))
        else:
            print("Erreur : chaque note doit être comprise entre 0 et 20.")


def generer_bulletin():
    matricule = input("Matricule de l'étudiant : ")
    etudiant = rechercher_etudiant(matricule)
    if etudiant == False:
        print("Aucun étudiant avec ce matricule.")
    elif "notes" not in etudiant:
        print("Cet étudiant n'a pas encore de notes.")
    else:
        print("==================================")
        print("         BULLETIN DE NOTES")
        print("==================================")
        print("Matricule :", etudiant["matricule"])
        print("Nom       :", etudiant["nom"])
        print("Prénom    :", etudiant["prenom"])
        print("Matières          Notes")
        print("----------------------------------")
        for matiere in etudiant["notes"]:
            print(matiere, "      ", etudiant["notes"][matiere])
        print("----------------------------------")
        print("Moyenne générale :", round(etudiant["moyenne"], 2))
        if etudiant["moyenne"] >= 10:
            print("Décision : ADMIS")
        else:
            print("Décision : AJOURNE")
        print("==================================")


def statistiques_classe():
    moyennes = []
    admis = 0
    ajournes = 0
    for e in etudiants:
        if "moyenne" in e:
            moyennes.append(e["moyenne"])
            if e["moyenne"] >= 10:
                admis += 1
            else:
                ajournes += 1

    print("==================================")
    print("     STATISTIQUES DE LA CLASSE")
    print("==================================")
    print("Nombre d'étudiants :", len(etudiants))
    print("Étudiants évalués :", len(moyennes))
    print("Étudiants admis :", admis)
    print("Étudiants ajournés :", ajournes)
    if len(moyennes) > 0:
        total = 0
        for m in moyennes:
            total += m
        print("Moyenne de la classe :", round(total / len(moyennes), 2))
        print("Meilleure moyenne :", round(max(moyennes), 2))
        print("Plus faible moyenne :", round(min(moyennes), 2))
        print("Étudiants ayant une moyenne >= 15 :")
        for e in etudiants:
            if "moyenne" in e and e["moyenne"] >= 15:
                print("-", e["prenom"], e["nom"], ":", round(e["moyenne"], 2))
    else:
        print("Aucun étudiant évalué.")
    print("==================================")
# ===== Partie 9 - Tâche 16 : fonction lambda =====
moyenne_trois_notes = lambda a, b, c: (a + b + c) / 3
print("Test de la lambda :", moyenne_trois_notes(15, 12, 16))

# ===== Programme principal =====
choix = ""
while choix != "7":
    afficher_menu()
    choix = input("Votre choix : ")

    if choix == "1":
        ajouter_etudiant()
    elif choix == "2":
        afficher_etudiants()
    elif choix == "3":
        matricule_cherche = input("Matricule à rechercher : ")
        etudiant_trouve = rechercher_etudiant(matricule_cherche)
        if etudiant_trouve == False:
            print("Aucun étudiant avec ce matricule.")
        else:
            print("Trouvé :", etudiant_trouve["nom"], etudiant_trouve["prenom"])
    elif choix == "4":
        saisir_notes()
    elif choix == "5":
        generer_bulletin()
    elif choix == "6":
        statistiques_classe()
    elif choix == "7":
        print("Au revoir !")
    else:
        print("Choix invalide, entrez un nombre entre 1 et 7.")