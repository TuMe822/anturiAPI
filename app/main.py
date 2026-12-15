# AnturiAPI:n pääsovellusmoduuli
from fastapi import FastAPI

# FastAPI-sovelluksen luonti ja reitit
app = FastAPI(title="AnturiAPI")

# Juuri-reitti
@app.get("/")
def read_root():
    return {
        "message": "AnturiAPI is running",
        "version": "0.1.0"
    }
