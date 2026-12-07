import json
import os
import boto3

s3 = boto3.client("s3")
BUCKET = os.environ['BUCKET_NAME']

def lambda_handler(event, context):
    s3.put_object(Bucket = BUCKET, Key = "hello.txt", Body = b"Hello from a private subnet")
    obj = s3.get_object(Bucket = BUCKET, Key = "hello.txt")
    message = obj["Body"].read().decode()
    return {
        "statusCode": 200,
        "headers": { "Content-Type":"application/json"},
        "body":json.dumps({"message":message}),
    }