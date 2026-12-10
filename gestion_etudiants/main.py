
# Projet fil rouge Python - Gestion des étudiants
# Partie 1 : types de base, variables, opérateurs, entrées/sorties, conditions

# Matricules déjà existants (provisoire, on utilisera une liste plus tard)
matricules_existants = "ETU001 ETU002 ETU003"

print("=== ENREGISTREMENT D'UN ETUDIANT ===")
matricule = input("Matricule : ").upper()
nom = input("Nom : ").upper()
prenom = input("Prénom : ").capitalize()
age = int(input("Age : "))
filiere = input("Filière : ")

if age < 16:
    print("Erreur : l'âge doit être supérieur ou égal à 16 ans.")
elif matricule in matricules_existants.split():
    print("Erreur : ce matricule existe déjà.")
else:
    print("Etudiant enregistré avec succès !")
    print()
    print("===== RESUME =====")
    print(f"Matricule : {matricule}")
    print(f"Nom       : {nom}")
    print(f"Prénom    : {prenom}")
    print(f"Age       : {age} ans")
    print(f"Filière   : {filiere}")
    print("==================")