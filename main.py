from consommation import calculer_consommation
from modules import calculer_modules
from stockage import dimensionner_stockage
from reseau import dimensionner_reseau


def main():
    total, puissance = calculer_consommation()
    puissance_champ = calculer_modules(total)
    stockage = input("Avec batteries ? (yes/no) : ").lower()
    if stockage == "yes":
        dimensionner_stockage(total, puissance, puissance_champ)
    else:
        dimensionner_reseau(puissance_champ)


main()