import os
import boto3
from botocore.exceptions import ClientError

def upload_files_to_s3(folder_path, bucket_name, prefix=""):
    # Initialize S3 client
    s3_client = boto3.client('s3')

    # Check if the folder exists
    if not os.path.exists(folder_path):
        print(f"Error: The folder '{folder_path}' does not exist.")
        return

    # Walk through the directory
    for root, dirs, files in os.walk(folder_path):
        for filename in files:
            local_path = os.path.join(root, filename)
            
            # Calculate relative path for S3 key
            # This ensures we don't upload the absolute path structure
            relative_path = os.path.relpath(local_path, folder_path)
            
            # Create the S3 key (path in the bucket)
            s3_key = os.path.join(prefix, relative_path).replace("\\", "/")

            try:
                # Upload the file to S3
                s3_client.upload_file(local_path, bucket_name, s3_key)
                print(f"Successfully uploaded {filename} to s3://{bucket_name}/{s3_key}")
            except ClientError as e:
                print(f"Error uploading {filename}: {e}")

if __name__ == "__main__":
    # Folder path containing your PDF documents
    folder_path = "spec-sheets"
    
    # S3 bucket name (Updated with your specific Account ID from Stack 1)
    bucket_name = "bedrock-kb-072490200088" 
    
    # S3 prefix (This creates a 'virtual folder' inside the bucket)
    prefix = "spec-sheets" 
    
    print(f"Starting upload to bucket: {bucket_name}...")
    upload_files_to_s3(folder_path, bucket_name, prefix)
    print("Upload process finished.")