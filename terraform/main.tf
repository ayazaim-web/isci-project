terraform {
  required_version = ">= 1.5.0"
}

resource "local_file" "isci_inventory" {
  filename = "${path.module}/inventory.txt"

  content = <<-EOT
  ISCI Infrastructure
  Environment: Local Lab
  Server: Ubuntu
  Orchestrator: K3s
  EOT
}
