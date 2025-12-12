resource "google_bigquery_dataset" "pharmacy" {
  dataset_id                  = "pharmacy_data"
  location                    = "US"
  delete_contents_on_destroy  = true
}

resource "google_bigquery_table" "medicines" {
  dataset_id = google_bigquery_dataset.pharmacy.dataset_id
  table_id   = "medicines"

  schema = <<EOF
[
  {"name": "id", "type": "STRING", "mode": "REQUIRED"},
  {"name": "name", "type": "STRING", "mode": "NULLABLE"},
  {"name": "category", "type": "STRING", "mode": "NULLABLE"},
  {"name": "price", "type": "FLOAT", "mode": "NULLABLE"},
  {"name": "stock", "type": "INTEGER", "mode": "NULLABLE"}
]
EOF
}
