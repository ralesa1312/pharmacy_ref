import os
from google.cloud import bigquery

# Chemin vers le fichier déposé par Ansible
os.environ["GOOGLE_APPLICATION_CREDENTIALS"] = "gcp-key.json"

client = bigquery.Client()
# Vous pouvez maintenant interagir avec 'pharmacy_data.medicines' [cite: 5]
