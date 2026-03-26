from random import randint

def choisir_humain():
    while True:
        choix = input("Choisissez pierre, feuille ou ciseau : ")
        if choix in ["pierre", "feuille", "ciseau"]:
            return choix
        else:
            print("Choix invalide. Veuillez réessayer.")

def choisir_ordinateur():
    return ["pierre", "feuille", "ciseau"][randint(0, 2)]

def determiner_gagnant(choix1, choix2):
    if choix1 == choix2:
        return 0
    elif (choix1 == "pierre" and choix2 == "ciseau") or (choix1 == "feuille" and choix2 == "pierre") or (choix1 == "ciseau" and choix2 == "feuille"):
        return 1
    else:
        return 2

def jouer_manche():
    choix_joueur1 = choisir_humain()
    choix_joueur2 = choisir_ordinateur()
    resultat = determiner_gagnant(choix_joueur1, choix_joueur2)
    print(f"Joueur 1 choisit {choix_joueur1}, Joueur 2 choisit {choix_joueur2}.")
    if resultat == 0:
        print("Égalité !")
    else:
        print(f"Joueur {resultat} gagne la manche.")
    return resultat

def jouer_partie(nb_manches):
    score_joueur1 = 0
    score_joueur2 = 0

    for _ in range(nb_manches):
        resultat_manche = jouer_manche()
        if resultat_manche == 1:
            score_joueur1 += 1
        elif resultat_manche == 2:
            score_joueur2 += 1

    if score_joueur1 > score_joueur2:
        print("Joueur 1 gagne la partie.")
    elif score_joueur2 > score_joueur1:
        print("Joueur 2 gagne la partie.")
    else:
        print("Partie terminée en égalité. Passons à la mort subite.")
        gagnant_mort_subite = mort_subite()
        print(f"Gagnant de la mort subite : Joueur {gagnant_mort_subite}")

def mort_subite():
    score_joueur1 = 0
    score_joueur2 = 0

    while True:
        resultat_manche = jouer_manche()
        if resultat_manche == 1:
            score_joueur1 += 1
        elif resultat_manche == 2:
            score_joueur2 += 1

        if score_joueur1 > score_joueur2:
            return 1
        elif score_joueur2 > score_joueur1:
            return 2

jouer_partie(5)


# Pour lancer le jeu, appelez la fonction jouer_partie avec le nombre de manches souhaité :
# jouer_partie(5)

