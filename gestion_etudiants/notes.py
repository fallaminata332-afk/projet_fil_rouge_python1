# Module notes : saisie des notes, moyenne et bulletin
from etudiants import rechercher_etudiant

moyenne_trois_notes = lambda a, b, c: (a + b + c) / 3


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