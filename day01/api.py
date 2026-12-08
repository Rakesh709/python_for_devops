from fastapi import FastAPI
from system_utils import get_system_details

import boto3

s3 = boto3.resource('s3')

app = FastAPI(
    title="Devops utitlity api"
)

@app.get("/hello")
def hello():
    """ devops utility"""
    return {
        "message": "hello to devops"
    }

@app.get("/metrics")
def metrics():
    """ This api shows the system info like cpu memory disk"""
    return get_system_details()


@app.get("/aws/s3")
def get_bucket():
    buckets=[]
    for bucket in s3.buckets.all():
        bucket.append(bucket)
    return buckets

