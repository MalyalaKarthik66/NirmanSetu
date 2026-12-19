terraform {
  required_version = ">= 1.5.0"

  required_providers {
    render = {
      source  = "render-oss/render"
      version = "~> 1.3"
    }
  }
}

# Set RENDER_API_KEY in environment when applying Terraform against Render Cloud.
provider "render" {}

output "architecture_summary" {
  value = {
    project         = var.project_name
    environment     = var.environment
    api_service     = "${var.project_name}-main-api"
    gazette_service = "${var.project_name}-telangana-egazette"
    portal_service  = "${var.project_name}-portal"
    lab_service     = "${var.project_name}-regulatory-lab"
    github_repo     = var.github_repo_url
  }
}
