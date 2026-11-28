terraform {
  required_providers {
    aws = {
      source  = "hashicorp/aws"
      version = "~> 6.0"
    }
  }
}

provider "aws" {
  region = "us-east-1"
}

data "aws_s3_bucket" "lakehouse" {
  bucket = var.bucket_name
}

output "lakehouse_bucket_arn" {
  description = "ARN of the AdventureWorks S3 bucket"
  value       = data.aws_s3_bucket.lakehouse.arn
}


resource "aws_s3_bucket" "terraform_practice" {
  bucket = "adventureworks-terraform-practice-2026"

  tags = local.common_tags
}

resource "aws_s3_bucket_versioning" "practice_versioning" {
  bucket = aws_s3_bucket.terraform_practice.id

  versioning_configuration {
    status = "Enabled"
  }
}


locals {
  project_name = "adventureworks"
  environment  = "learning"

  common_tags = {
    Project     = local.project_name
    Environment = local.environment
    ManagedBy   = "Terraform"
  }
}

data "aws_caller_identity" "current" {}


resource "aws_s3_bucket" "data_layers" {
  for_each = toset(["bronze", "silver"])

  bucket = "${local.project_name}-${local.environment}-${data.aws_caller_identity.current.account_id}-${each.key}"

  tags = merge(local.common_tags, {
    DataLayer = each.key
  })
}