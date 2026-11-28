import boto3
from pathlib import Path

bucket_name = "adventureworks-lakehouse-1"
prefix = "bronze/adventureworks/"

local_folder = Path("data/bronze")
local_folder.mkdir(parents=True, exist_ok=True)

s3 = boto3.client("s3")

paginator = s3.get_paginator("list_objects_v2")

for page in paginator.paginate(Bucket=bucket_name, Prefix=prefix):
    for obj in page.get("Contents", []):
        file_name = obj["Key"].split("/")[-1]

        if not file_name.endswith(".parquet"):
            continue

        local_path = local_folder / file_name

        s3.download_file(
            bucket_name,
            obj["Key"],
            str(local_path)
        )

        print(f"Downloaded: {file_name}")

print("S3 Bronze download completed!")