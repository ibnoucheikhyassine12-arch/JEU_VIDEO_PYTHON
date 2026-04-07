

# Dictionnaire des personnages jouables
personnages = {
    "Guerrier":   {"ATK": 15, "DEF": 10, "PV": 100},
    "Mage":       {"ATK": 20, "DEF": 5,  "PV": 80},
    "Archer":     {"ATK": 18, "DEF": 7,  "PV": 90},
    "Voleur":     {"ATK": 22, "DEF": 8,  "PV": 85},
    "Paladin":    {"ATK": 14, "DEF": 12, "PV": 110},
    "Sorcier":    {"ATK": 25, "DEF": 3,  "PV": 70},
    "Chevalier":  {"ATK": 17, "DEF": 15, "PV": 120},
    "Moine":      {"ATK": 19, "DEF": 9,  "PV": 95},
    "Berserker":  {"ATK": 23, "DEF": 6,  "PV": 105},
    "Chasseur":   {"ATK": 16, "DEF": 11, "PV": 100}
}

# Dictionnaire des monstres
monstres = {
    "Gobelin":    {"ATK": 10, "DEF": 5,  "PV": 50},
    "Orc":        {"ATK": 20, "DEF": 8,  "PV": 120},
    "Dragon":     {"ATK": 35, "DEF": 20, "PV": 300},
    "Zombie":     {"ATK": 12, "DEF": 6,  "PV": 70},
    "Troll":      {"ATK": 25, "DEF": 15, "PV": 200},
    "Spectre":    {"ATK": 18, "DEF": 10, "PV": 100},
    "Golem":      {"ATK": 30, "DEF": 25, "PV": 250},
    "Vampire":    {"ATK": 22, "DEF": 12, "PV": 150},
    "Loup-garou": {"ATK": 28, "DEF": 18, "PV": 180},
    "Squelette":  {"ATK": 15, "DEF": 7,  "PV": 90}
}


classement = []


def afficher_liste_personnages():
    print("\n======= Personnages disponibles =======")
    for nom, stats in personnages.items():
        print(f"  {nom} - ATK: {stats['ATK']}, DEF: {stats['DEF']}, PV: {stats['PV']}")
    print("=======================================\n")


def afficher_equipe(equipe):
   
    print("\n------- Ton équipe -------")
    for i in range(len(equipe)):
        perso = equipe[i]
        print(f"  {i+1}. {perso['nom']} - ATK: {perso['ATK']} - DEF: {perso['DEF']} - PV: {perso['PV']}")
    print("--------------------------\n")


def afficher_classement():
    print("\n======= Classement Top 3 =======")
    if len(classement) == 0:
        print("  Aucun score enregistré pour l'instant.")
    else:
       
        top3 = sorted(classement, key=lambda x: x["vagues"], reverse=True)[:3]
        for i in range(len(top3)):
            print(f"  {i+1}. {top3[i]['pseudo']} - {top3[i]['vagues']} vagues")
    print("================================\n")


def sauvegarder_score(pseudo, vagues):
  
    classement.append({"pseudo": pseudo, "vagues": vagues})