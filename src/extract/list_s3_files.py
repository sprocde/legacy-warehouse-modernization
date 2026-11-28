import boto3

bucket_name = "adventureworks-lakehouse-1"
prefix = "bronze/adventureworks/"

s3 = boto3.client("s3")

response = s3.list_objects_v2(
    Bucket=bucket_name,
    Prefix=prefix
)

for obj in response.get("Contents", []):
    print(obj["Key"], obj["Size"])