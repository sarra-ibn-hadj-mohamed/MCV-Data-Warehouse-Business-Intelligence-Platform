import pygrametl
from pygrametl.datasources import CSVSource
from pygrametl.tables import Dimension, FactTable
import psycopg2
import numpy as np

import sys
import io

sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')

# Connexion à PostgreSQL
pgconn = psycopg2.connect(
    host="localhost",
    database="cardio_DWH",
    user="postgres",
    password="sarra"
)
connection = pygrametl.ConnectionWrapper(pgconn)
connection.setasdefault()

# Définition des dimensions 
patient_dim = Dimension(
    name='dim_patient',
    key='id_patient',
    attributes=['age', 'sex']
)

temps_dim = Dimension(
    name='dim_temps',
    key='id_temps',
    attributes=['jour', 'mois', 'annee']
)

maladie_dim = Dimension(
    name='dim_maladie',
    key='id_maladie',
    attributes=['chest_pain_type', 'resting_ecg', 'st_slope', 'target']
)

risque_dim = Dimension(
    name='dim_risque',
    key='id_risque',
    attributes=['fasting_blood_sugar', 'exercise_angina', 'hypertension']
)

# Définition de la table de faits 
fait_table = FactTable(
    name='fait_maladie_cardiaque',
    keyrefs=['id_patient', 'id_temps', 'id_maladie', 'id_risque'],
    measures=['cholesterol', 'resting_bp', 'max_heart_rate', 'oldpeak']
)

# Lecture du fichier CSV 
with open('heart_statlog_cleveland_hungary_final.csv', 'r') as csvfile:
    source = CSVSource(csvfile, delimiter=',')

    for row in source:
        # Transformation des données 
        # Conversion sexe (0/1 → Femme/Homme)
        row['sex'] = 'Femme' if row['sex'] == '0' else 'Homme'

        # Ajout de la dimension temps artificielle
        row['jour'] = np.random.randint(1, 29)
        row['mois'] = np.random.randint(1, 13)
        row['annee'] = np.random.randint(2020, 2023)

        # Calcul de l'hypertension
        row['hypertension'] = 1 if float(row['resting bp s']) >= 140 else 0

        # Renommage des colonnes pour correspondre aux dimensions
        row['chest_pain_type'] = row['chest pain type']
        row['resting_ecg'] = row['resting ecg']
        row['st_slope'] = row['ST slope']
        row['resting_bp'] = row['resting bp s']
        row['max_heart_rate'] = row['max heart rate']
        row['fasting_blood_sugar'] = row['fasting blood sugar']
        row['exercise_angina'] = row['exercise angina']

        # Chargement dans les dimensions 
        row['id_patient'] = patient_dim.ensure(row)
        row['id_temps'] = temps_dim.ensure(row)
        row['id_maladie'] = maladie_dim.ensure(row)
        row['id_risque'] = risque_dim.ensure(row)

        # Chargement dans la table de faits 
        fait_table.insert(row)

# Valider et fermer 
connection.commit()
pgconn.close()
print("ETL avec pygramETL termine avec succes !")