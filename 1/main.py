from fastapi import FastAPI

import utils.transport
import utils.session
app= FastAPI()

@app.get("/")
def home():
    return{"message":"Hello Without vern"}