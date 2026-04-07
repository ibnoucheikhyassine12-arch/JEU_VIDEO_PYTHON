from game import lancer_jeu
from utils import afficher_classement


def afficher_menu():
    print("\n" + "==============================")
    print("       JEU DE COMBAT")
    print("==============================")
    print("  1. Demarrer le jeu")
    print("  2. Afficher le classement")
    print("  3. Quitter")
    print("==============================")


def demarrer_jeu():
    
    while True:
        pseudo = input("\nEntrez votre pseudo : ").strip()
        if pseudo == "":
            print("Le pseudo ne peut pas être vide !")
        else:
            break

    lancer_jeu(pseudo)


def main():
    
    while True:
        afficher_menu()
        choix = input("\nEntrez votre choix : ").strip()

        if choix == "1":
            demarrer_jeu()
        elif choix == "2":
            afficher_classement()
        elif choix == "3":
            print("\nAu revoir !\n")
            break
        else:
            print("Choix invalide. Entre 1, 2 ou 3.")


if __name__ == "__main__":
    main()

      



    


    