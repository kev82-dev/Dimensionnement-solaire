import math
from constantes import DOD, ETA

def dimensionner_stockage(total, puissance, puissance_champ):
    tension_batterie = int(input("Tension d'une batterie en V : "))
    capacite_nominale = float(input("Capacité d'une batterie en Ah : "))
    tension_parc = int(input("Tension du parc en V : "))
    autonomie_h = float(input("Autonomie souhaitée en heures : "))

    capacite_parc = (total * autonomie_h / 24) / (tension_parc * DOD * ETA)
    serie = math.ceil(tension_parc / tension_batterie)
    parallele = math.ceil(capacite_parc / capacite_nominale)

    print(f"Capacité nécessaire : {round(capacite_parc)} Ah")
    print(f"{serie * parallele} batteries : {serie} en série x {parallele} en parallèle")
    print(f"Onduleur : au moins {round(puissance * 1.25)} W")
    print(f"Régulateur : au moins {round(puissance_champ / tension_parc * 1.25, 1)} A")