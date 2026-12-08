#pip install boto3

#iam -user - 

# aws sdk like boto3 

# aws configure

import boto3

#s3= boto3.resource('s3')

s3_client = boto3.client('s3')

# for bucket in s3.buckets.all():
#     if "powered" in bucket.name:
#         print(bucket.name)


file_name="C:\Users\kumar\Desktop\python_for_DevOps\day01\api.py"
object_name="api.py"
bucket="devops-ai-powered"

response = s3_client.upload_file(file_name, bucket,object_name)

