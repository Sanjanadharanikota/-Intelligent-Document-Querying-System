provider "aws" {
  region = "us-east-1"
}

module "bedrock_kb" {
  source = "../modules/bedrock_kb"

  knowledge_base_name        = "my-bedrock-kb"
  knowledge_base_description = "Knowledge base connected to Aurora database"

  # Aurora Configuration (Hardcoded from Stack 1 Outputs)
  aurora_arn         = "arn:aws:rds:us-east-1:072490200088:cluster:my-aurora-serverless"
  aurora_db_name     = "myapp"
  aurora_endpoint    = "my-aurora-serverless.cluster-cp4s7lofv9pp.us-east-1.rds.amazonaws.com"
  aurora_table_name  = "bedrock_integration.bedrock_kb"

  # Schema Mapping
  aurora_primary_key_field = "id"
  aurora_metadata_field    = "metadata"
  aurora_text_field        = "chunks"
  
  # NOTE: We must use the spelling 'verctor' to match the module's variable name
  aurora_verctor_field     = "embedding"

  # Credentials
  aurora_username   = "dbadmin"
  aurora_secret_arn = "arn:aws:secretsmanager:us-east-1:072490200088:secret:my-aurora-serverless-pJGtYE"

  # S3 Configuration
  s3_bucket_arn = "arn:aws:s3:::bedrock-kb-072490200088"
}