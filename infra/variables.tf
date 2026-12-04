variable "project_name" {
  type    = string
  default = "cloud-demo"
}

variable "environment" {
  type    = string
  default = "dev"
  validation {
    condition     = contains(["dev", "test", "prod"], var.environment)
    error_message = "Допустимые значения: dev, test, prod."
  }
}

variable "replicas" {
  type    = number
  default = 3
  validation {
    condition     = var.replicas >= 1 && var.replicas <= 5
    error_message = "Количество реплик должно быть от 1 до 5."
  }
}

variable "owner" {
  type    = string
  default = "student-cloud"
}
