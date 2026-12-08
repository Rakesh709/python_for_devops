from fastapi import FastAPI
from system_utils import get_system_details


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