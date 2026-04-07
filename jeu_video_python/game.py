

import random
from utils import personnages, monstres, afficher_equipe, afficher_liste_personnages, sauvegarder_score, afficher_classement


def choisir_equipe():
    """
    Demande au joueur de choisir 3 personnages.
    Retourne une liste de 3 dictionnaires.
    Chaque dico = {"nom": "...", "ATK": ..., "DEF": ..., "PV": ...}
    """
    equipe = []

    print("\nChoisissez votre équipe de 3 personnages !")
    print("ATTENTION : chaque personnage ne peut être choisi qu'une seule fois.\n")
    afficher_liste_personnages()

    while len(equipe) < 3:
        choix = input(f"Choisissez le personnage n°{len(equipe)+1} : ").strip()

        if choix not in personnages:
            print(f"  '{choix}' n'existe pas. Vérifie l'orthographe !\n")
            continue

      
        noms_deja_choisis = []
        for p in equipe:
            noms_deja_choisis.append(p["nom"])

        if choix in noms_deja_choisis:
            print(f"  '{choix}' est déjà dans ton équipe !\n")
            continue
      
        nouveau_perso = personnages[choix].copy()
        
        nouveau_perso["nom"] = choix
        equipe.append(nouveau_perso)
        print(f"  {choix} ajouté à l'équipe !\n")

    return equipe


def calculer_degats(atk_attaquant, def_defenseur):
    """
    Calcule les dégâts réels.
    degats = ATK attaquant - DEF defenseur
    Minimum 1 pour toujours infliger au moins 1 dégât.
    """
    degats = atk_attaquant - def_defenseur
    if degats < 1:
        degats = 1
    return degats


def combat_vague(equipe, monstre):
    """
    Gère un round complet entre l'équipe et un monstre.
    - equipe  : liste de dicos personnages
    - monstre : un dico monstre {"nom": ..., "ATK": ..., "DEF": ..., "PV": ...}

    Retourne :
      "victoire" si le monstre est mort
      "defaite"  si toute l'équipe est morte
      "continue" si personne n'est mort ce round
    """

    
    for perso in equipe:
       
        if perso["PV"] <= 0:
            continue

        degats = calculer_degats(perso["ATK"], monstre["DEF"])
        monstre["PV"] = monstre["PV"] - degats
        print(f"  /\  {perso['nom']} inflige {degats} dégâts à {monstre['nom']} (PV restants: {monstre['PV']})")

        
        if monstre["PV"] <= 0:
            print(f"\n  {monstre['nom']} est vaincu !\n")
            return "victoire"

  
    persos_vivants = []
    for p in equipe:
        if p["PV"] > 0:
            persos_vivants.append(p)

    
    cible = random.choice(persos_vivants)
    degats = calculer_degats(monstre["ATK"], cible["DEF"])
    cible["PV"] = cible["PV"] - degats
    print(f"\n  {monstre['nom']} attaque {cible['nom']} et inflige {degats} dégâts (PV restants: {cible['PV']})")

    
    equipe_en_vie = False
    for p in equipe:
        if p["PV"] > 0:
            equipe_en_vie = True
            break  

    if equipe_en_vie == False:
        print("\n  Toute ton équipe est morte...\n")
        return "defaite"

    
    return "continue"


def lancer_jeu(pseudo):
    """
    Fonction principale du jeu.
    Gère la boucle de vagues infinie jusqu'à la défaite.
    """
    print(f"\nBienvenue {pseudo} ! Que l'aventure commence !\n")

   
    equipe = choisir_equipe()
    print("Ton équipe est prête !")
    afficher_equipe(equipe)

    vagues_survived = 0

    
    while True:
        vagues_survived += 1
        print(f"\n========================================")
        print(f"  VAGUE {vagues_survived}")
        print(f"========================================")

        
        nom_monstre = random.choice(list(monstres.keys()))

        
        monstre_actuel = monstres[nom_monstre].copy()
        monstre_actuel["nom"] = nom_monstre

        print(f"\n  Un {monstre_actuel['nom']} apparait !")
        print(f"  Stats : ATK: {monstre_actuel['ATK']}, DEF: {monstre_actuel['DEF']}, PV: {monstre_actuel['PV']}\n")

        
        while True:
            resultat = combat_vague(equipe, monstre_actuel)

            if resultat == "victoire":
                print("  Tu passes à la vague suivante !")
                afficher_equipe(equipe)
                break  

            elif resultat == "defaite":
                print(f"\n========================================")
                print(f"  GAME OVER - {pseudo}")
                print(f"  Tu as survécu à {vagues_survived - 1} vague(s) !")
                print(f"========================================\n")

                sauvegarder_score(pseudo, vagues_survived - 1)
                afficher_classement()
                return  

            
    






        
              

           

       
      




            

    



