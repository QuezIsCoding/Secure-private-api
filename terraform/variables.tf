variable "region" {
  type    = string
  default = "us-east-1"
}

variable "name_prefix" {
  type    = string
  default = "secure-api-tf"
}

variable "vpc_cidr" {
  type    = string
  default = "10.1.0.0/16"
}