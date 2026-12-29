def calculer_consommation():
    total = 0
    puissance = 0
    reponse = "yes"
    while reponse == "yes":
        conso = float(input("Puissance de l'appareil en W : "))
        nombre = int(input("Nombre d'appareils : "))
        time_h = float(input("Durée d'utilisation par jour en h : "))
        total += conso * time_h * nombre
        puissance += conso * nombre
        reponse = input("Ajouter un autre appareil ? (yes/no) : ").lower()
    print(f"Consommation totale : {total} Wh/j")
    return total, puissance