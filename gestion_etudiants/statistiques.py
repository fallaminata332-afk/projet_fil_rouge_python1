# Module statistiques : statistiques de la classe
from etudiants import liste_etudiants


def statistiques_classe():
    moyennes = []
    admis = 0
    ajournes = 0
    for e in liste_etudiants:
        if "moyenne" in e:
            moyennes.append(e["moyenne"])
            if e["moyenne"] >= 10:
                admis += 1
            else:
                ajournes += 1

    print("==================================")
    print("     STATISTIQUES DE LA CLASSE")
    print("==================================")
    print("Nombre d'étudiants :", len(liste_etudiants))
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
        for e in liste_etudiants:
            if "moyenne" in e and e["moyenne"] >= 15:
                print("-", e["prenom"], e["nom"], ":", round(e["moyenne"], 2))
    else:
        print("Aucun étudiant évalué.")
    print("==================================")