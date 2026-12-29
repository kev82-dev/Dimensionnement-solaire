# Dimensionnement solaire

Outil en Python pour le **pré-dimensionnement** d'une installation photovoltaïque à Ouagadougou, avec batteries (site isolé) ou raccordée au réseau (sans stockage).

> Version 1. Les résultats sont des estimations et ne remplacent pas une étude complète.

## Fonctionnalités

- [x] Bilan de la consommation journalière
- [x] Puissance crête, nombre de modules et montage série/parallèle
- [x] Avec batteries : parc lithium, puissance de l'onduleur, courant du régulateur
- [x] Sans stockage : puissance indicative de l'onduleur réseau
- [ ] Contrôle des saisies
- [ ] Vérifications électriques complètes
- [ ] Câbles et protections

## Utilisation

Python 3 est nécessaire. Dans le dossier du projet :

```
python main.py
```

Répondre `yes` ou `no` aux questions et utiliser un point pour les décimales.

## Hypothèses

| Paramètre | Valeur |
|---|---|
| Irradiation du mois le plus faible (horizontale, RETScreen) | 5,32 kWh/m²/j |
| Ratio de performance | 0,75 |
| Profondeur de décharge (lithium LiFePO4) | 0,8 |
| Rendement batteries et conversion | 0,85 |

## Formules

- Puissance crête : `Pc = Ej / (HSP × PR)`
- Modules : `Pc / Pm`, arrondi à l'entier supérieur
- Modules en série (maximum) : `V_max / (Voc × 1,15)`, arrondi à l'entier inférieur
- Capacité (Ah) : `C = (Ej × autonomie_h / 24) / (U × DoD × η)`
- Onduleur avec batteries : puissance totale des appareils × 1,25
- Régulateur : `(puissance des modules installés / U) × 1,25`

## Exemple

5 lampes de 10 W (6 h) et 1 ventilateur de 50 W (8 h), modules de 100 W, batteries 12 V 100 Ah, parc 24 V, 48 h d'autonomie :

- Consommation : 700 Wh/j
- Puissance crête : 175 Wc, soit 2 modules en série
- Capacité : 86 Ah, soit 2 batteries en série
- Onduleur : au moins 125 W
- Régulateur : au moins 10,4 A

## Organisation du code

| Fichier | Rôle |
|---|---|
| `main.py` | Lancement du programme |
| `constantes.py` | Hypothèses |
| `consommation.py` | Bilan des appareils |
| `modules.py` | Modules photovoltaïques |
| `stockage.py` | Batteries, onduleur, régulateur |
| `reseau.py` | Cas sans stockage |

## Auteur

SOME L.E. Kevin, étudiant à l'Institut 2iE (Ouagadougou)


## Sources 
- Pr Y. Moussa SORO, cours « Alimentation énergétique des pompes », Institut 2iE.
- [Projet-photovoltaique.info](https://www.projet-photovoltaique.info/calcul-du-dimensionnement-dun-projet-photovoltaique-methodes-et-outils/) : méthodes et outils de dimensionnement.
- RETScreen : données d'irradiation de Ouagadougou.
