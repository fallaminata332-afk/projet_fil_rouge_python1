# Projet fil rouge Python - Gestion des étudiants
# Partie 1 : types de base, variables, opérateurs, entrées/sorties, conditions

# Matricules déjà existants (provisoire, on utilisera une liste plus tard)
matricules_existants = "ETU001 ETU002 ETU003"

# Partie 4 : tuple des filières
FILIERES = ("GELO", "SRT", "DevWeb")

# Partie 5 : liste des étudiants
etudiants = []
print("=== ENREGISTREMENT D'UN ETUDIANT ===")
print("Filières disponibles :")
for fil in FILIERES:
    print("-", fil)
print("Nombre de filières :", len(FILIERES))
matricule = input("Matricule : ").upper()
nom = input("Nom : ").upper()
prenom = input("Prénom : ").capitalize()
age = int(input("Age : "))
filiere = input("Filière : ")

python
if age < 16:
    print("Erreur : l'âge doit être supérieur ou égal à 16 ans.")
elif filiere not in FILIERES:
    print("Erreur : filière inconnue. Choisissez parmi GELO, SRT ou DevWeb.")
elif matricule in matricules_existants.split():
    print("Erreur : ce matricule existe déjà.")
else:

    # Partie 3 : dictionnaire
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
    print(f"Matricule : {etudiant['matricule']}")
    print(f"Nom       : {etudiant['nom']}")
    print(f"Prénom    : {etudiant['prenom']}")
    print(f"Age       : {etudiant['age']} ans")
    print(f"Filière   : {etudiant['filiere']}")
    print("==================")
# Partie 5 - Tâche 11 : tests avec des données d'exemple
# a) Ajouter plusieurs étudiants
etudiants.extend([
    {"matricule": "ETU001", "nom": "DIOP", "prenom": "Ali", "age": 20, "filiere": "GELO"},
    {"matricule": "ETU002", "nom": "SARR", "prenom": "Fatou", "age": 19, "filiere": "SRT"},
    {"matricule": "ETU003", "nom": "FALL", "prenom": "Moussa", "age": 22, "filiere": "DevWeb"}
])
# b) Afficher la liste complète
print("Liste des étudiants :")
for e in etudiants:
    print(e["matricule"], e["nom"], e["prenom"], e["age"], e["filiere"])
    # c) Nombre total d'étudiants
print("Nombre total d'étudiants :", len(etudiants))
# Partie 2 : menu interactif (provisoire)
choix = ""
while choix != "7":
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
    choix = input("Votre choix : ")

    if choix in ("1", "2", "3", "4", "5", "6"):
        print("Fonctionnalité à venir...")
    elif choix == "7":
        print("Au revoir !")
    else:
        print("Choix invalide, entrez un nombre entre 1 et 7.")