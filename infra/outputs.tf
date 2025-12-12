output "service_account_email" {
  value = google_service_account.bq_sa.email
}

output "service_account_key" {
  value     = google_service_account_key.bq_key.private_key
  sensitive = true
}
