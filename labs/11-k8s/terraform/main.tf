terraform {
  required_version = ">= 1.9.0"
}

variable "environment" {
  type    = string
  default = "dev"
}

output "name_prefix" {
  value = "mlops-${var.environment}"
}
