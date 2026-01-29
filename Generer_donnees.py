# Pandas sert a manipuler des donnees en format tableau(DataFrame)
import pandas as pd

# Random sert a generer des nombres aleatoires
import random

# Creation d'une liste vide pour stocker les donnees
data = []

# Boucle pour generer 100 lignes de donnees( 100 etudiants)
for i in range(100):
    # generer un nbre aleatoire d'heures d'étude entre 1 et 8 heures par semaine
    heures = random.randint(1, 8)

    #Generer un taux de presence entre 40% et 100%
    presence = random.randint(40, 100)

    # generer un nombre d'absences entre 0 et 12
    absences = random.randint(0, 12)

    #Generer le nombre de devoirs rendus entre 0 et 10
    devoirs = random.randint(0, 10)

    #Generer une note de controle continue entre 5 et 18
    note = random.randint(5, 18)

    # Définition de la règle logique pour le résultat final
    # Si l'étudiant étudie au moins 4 heures,
    # a une présence d'au moins 70%,
    # et une note >= 10
    # alors il réussit (1)

    if heures >= 3 and presence >= 65 and note >= 10:
        resultat = 1 # Réussite
    else:
        resultat = 0 # Échec

    #Ajout de toutes les données dans la liste data

    data.append([
        heures,
        presence,
        absences,
        devoirs,
        note,
        resultat
    ])

# Création d'un DataFrame pandas à partir des données générées
# Les noms des colonnes sont précisés pour plus de clarté

df = pd.DataFrame(
    data,
    columns=[
        'heures_etude',
        'taux_presence',
        'absences',
        'devoirs_rendus',
        'note_controle',
        'resultat_final'
    ]
)

# Sauvegarde des données dans un fichier CSV
# index=False permet de ne pas ajouter une colonne d'index inutile

df.to_csv('donnees_etudiants.csv', index=False)

# Affichage d'un message de confirmation
print("Données générées et sauvegardées")