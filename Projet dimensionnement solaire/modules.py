import math
from constantes import HSP, PR


def calculer_modules(total):
    puissance_module = float(input("Puissance du module en W : "))
    Voc = float(input("Tension à vide du module en V : "))
    Isc = float(input("Courant de court-circuit du module en A : "))
    Vpp = float(input("Tension au point de puissance maximale en V : "))
    V_max = float(input("Tension PV maximale du régulateur ou de l'onduleur en V : "))

    pc = total / (HSP * PR)
    nombre_modules = math.ceil(pc / puissance_module)
    maximum_serie = math.floor(V_max / (Voc * 1.15))
    serie = min(maximum_serie, nombre_modules)
    parallele = math.ceil(nombre_modules / serie)
    nombre_installe = serie * parallele

    print(f"Puissance crête nécessaire : {round(pc)} Wc")
    print(f"{nombre_installe} modules : {serie} en série x {parallele} en parallèle")
    print(f"Tension Vpp de la chaîne : {serie * Vpp} V")
    print(f"Courant à admettre : {round(parallele * Isc * 1.25, 1)} A")
    return nombre_installe * puissance_module