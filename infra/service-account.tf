resource "google_service_account" "bq_sa" {
  account_id   = "bq-pharmacy"
  display_name = "BigQuery service account for pharmacy"
}

resource "google_project_iam_member" "bq_role" {
  project = var.project_id
  role    = "roles/bigquery.admin"
  member  = "serviceAccount:${google_service_account.bq_sa.email}"
}

resource "google_service_account_key" "bq_key" {
  service_account_id = google_service_account.bq_sa.name
}
