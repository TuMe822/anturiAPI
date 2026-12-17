# AnturiAPI:n pääsovellusmoduuli
from fastapi import FastAPI # FastAPI-sovelluskehys käyttöön
from app.database import init_database # Tietokannan alustamisfunktio 
from app.sensors import router as sensors_router # Anturien reititin käyttöön
from app.blocks import router as blocks_router # Lohkojen reititin käyttöön
from app.measurements import router as measurements_router # Mittausten reititin käyttöön
from app.errors import router as errors_router # Virhetapahtumien reititin käyttöön

# Tietokannan alustaminen sovelluksen käynnistyessä
init_database()

# FastAPI-sovelluksen luonti ja reitit
app = FastAPI(title="AnturiAPI")

# Reitit FastAPI-sovellukseen
app.include_router(sensors_router) # Anturien reitit käyttöön
app.include_router(blocks_router) # Lohkojen reitit käyttöön
app.include_router(measurements_router) # Mittausten reitit käyttöön
app.include_router(errors_router) # Virhetapahtumien reitit käyttöön

# Juuri-reitti sovelluksen tilan tarkistamiseen 
@app.get("/")
def read_root():
    return {
        "message": "AnturiAPI is running",
        "version": "0.1.0"
    }
