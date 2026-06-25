import os
import requests
import subprocess
from fastapi  import FastAPI

app= FastAPI()

@app.get("/health")
def health():
    return {"status" :  "OK"}

@app.get("/cpu")
def cpu_average(cpu: int):
    if cpu >=90:
        return {"status" : "CRITICAL", "value" : cpu}
    elif cpu >= 80:
        return{"status" : "WARNING", "value" : cpu}
    else:
        return{"status" : "OK", "value" : cpu}