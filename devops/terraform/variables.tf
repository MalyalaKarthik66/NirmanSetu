variable "project_name" {
  description = "Base identifier for NirmanSetu cloud resources"
  type        = string
  default     = "nirmansetu"
}

variable "environment" {
  description = "Deployment environment (staging | production)"
  type        = string
  default     = "production"
}

variable "github_repo_url" {
  description = "GitHub repository URL for Render/Vercel GitOps deployments"
  type        = string
  default     = "https://github.com/MalyalaKarthik66/NirmanSetu"
}

variable "render_region" {
  description = "Preferred Render region (singapore for lowest India latency)"
  type        = string
  default     = "singapore"
}
