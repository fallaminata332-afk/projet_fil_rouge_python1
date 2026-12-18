# Projet fil rouge Python - Gestion des étudiants

# ===== Données de départ =====
matricules_existants = "ETU001 ETU002 ETU003"

# Partie 4 : tuple des filières
FILIERES = ("GELO", "SRT", "DevWeb")

# Partie 5 : liste des étudiants
etudiants = []

# ===== Parties 1, 3, 4, 5 : saisie d'un étudiant =====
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

# ===== Partie 5 - Tâche 11 : tests avec des données d'exemple =====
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

# d) Rechercher un étudiant à partir de son matricule
matricule_cherche = "ETU002"
trouve = None
for e in etudiants:
    if e["matricule"] == matricule_cherche:
        trouve = e
if trouve is not None:
    print("Trouvé :", trouve["nom"], trouve["prenom"])
else:
    print("Aucun étudiant avec ce matricule.")

# e) Afficher un étudiant à partir de son indice
indice = 1
print("Étudiant à l'indice", indice, ":", etudiants[indice]["nom"], etudiants[indice]["prenom"])

# f) Vérifier si un étudiant appartient à la liste
candidat = {"matricule": "ETU001", "nom": "DIOP", "prenom": "Ali", "age": 20, "filiere": "GELO"}
if candidat in etudiants:
    print("Cet étudiant est dans la liste.")
else:
    print("Cet étudiant n'est pas dans la liste.")

# g) Trier les étudiants selon un critère (sans lambda)
critere = "nom"
for i in range(len(etudiants)):
    for j in range(i + 1, len(etudiants)):
        if etudiants[j][critere] < etudiants[i][critere]:
            temp = etudiants[i]
            etudiants[i] = etudiants[j]
            etudiants[j] = temp
print("Étudiants triés par", critere, ":")
for e in etudiants:
    print(e["matricule"], e["nom"], e["prenom"], e["age"])

# ===== Partie 6 - Tâche 12 : notes et moyenne =====
matricule_notes = "ETU001"
print("=== SAISIE DES NOTES de", matricule_notes, "===")
note_python = float(input("Note de Python : "))
note_maths = float(input("Note de Mathématiques : "))
note_anglais = float(input("Note d'Anglais : "))

if 0 <= note_python <= 20 and 0 <= note_maths <= 20 and 0 <= note_anglais <= 20:
    print("Notes valides.")
    notes = {
        "Python": note_python,
        "Mathématiques": note_maths,
        "Anglais": note_anglais
    }
    for e in etudiants:
        if e["matricule"] == matricule_notes:
            e["notes"] = notes
    moyenne = (notes["Python"] + notes["Mathématiques"] + notes["Anglais"]) / 3
    print("Moyenne :", round(moyenne, 2))
    for e in etudiants:
        if e["matricule"] == matricule_notes:
            e["moyenne"] = moyenne
else:
    print("Erreur : chaque note doit être comprise entre 0 et 20.")

# ===== Partie 7 - Tâche 13 : bulletin de notes =====
matricule_bulletin = "ETU001"
for e in etudiants:
    if e["matricule"] == matricule_bulletin:
        if "notes" in e:
            print("==================================")
            print("         BULLETIN DE NOTES")
            print("==================================")
            print("Matricule :", e["matricule"])
            print("Nom       :", e["nom"])
            print("Prénom    :", e["prenom"])
            print("Matières          Notes")
            print("----------------------------------")
            for matiere in e["notes"]:
                print(matiere, "      ", e["notes"][matiere])
            print("----------------------------------")
            print("Moyenne générale :", round(e["moyenne"], 2))
            if e["moyenne"] >= 10:
                print("Décision : ADMIS")
            else:
                print("Décision : AJOURNE")
            print("==================================")
        else:
            print("Cet étudiant n'a pas encore de notes.")
# ===== Partie 8 - Tâche 14 : statistiques de la classe =====
# Données d'exemple : notes de deux autres étudiants
for e in etudiants:
    if e["matricule"] == "ETU002":
        e["notes"] = {"Python": 17, "Mathématiques": 18, "Anglais": 16}
        e["moyenne"] = (17 + 18 + 16) / 3
    if e["matricule"] == "ETU003":
        e["notes"] = {"Python": 6, "Mathématiques": 8, "Anglais": 9}
        e["moyenne"] = (6 + 8 + 9) / 3

# Calcul des compteurs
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

# Affichage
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
# ===== Partie
#  2 : menu interactif (provisoire) =====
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
        