# Exemplo de infraestrutura como código para um Data Lake no AWS
# Este código é demonstrativo para mostrar competência em IaC

provider "aws" {
  region = "us-east-1"
}

resource "aws_s3_bucket" "data_lake_raw" {
  bucket = "bruno-data-platform-raw"
  tags = {
    Environment = "Dev"
    Project     = "ModernDataPlatform"
  }
}

resource "aws_s3_bucket" "data_lake_silver" {
  bucket = "bruno-data-platform-silver"
}

resource "aws_s3_bucket" "data_lake_gold" {
  bucket = "bruno-data-platform-gold"
}

resource "aws_iam_role" "glue_role" {
  name = "data-platform-glue-role"

  assume_role_policy = jsonencode({
    Version = "2012-10-17"
    Statement = [
      {
        Action = "sts:AssumeRole"
        Effect = "Allow"
        Principal = {
          Service = "glue.amazonaws.com"
        }
      },
    ]
  })
}
