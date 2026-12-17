# Lämpötilamittausten reitit ja käsittelijät
from datetime import datetime, timezone # Käytetään UTC-aikaleiman muodostamiseen
from fastapi import APIRouter, HTTPException # FastAPI:n reitittimen ja poikkeusten käsittelyyn
from app.database import get_connection # Tietokantayhteyden muodostamiseen käytettävä funktio
from app.models import MeasurementCreate, MeasurementResponse # Pydantic-mallit mittausten tietojen validointiin ja palauttamiseen

# Mittausten reititin
router = APIRouter(tags=["Measurements"])


# Reitti lämpötilamittauksen vastaanottamiseen
@router.post("/sensors/{sensor_id}/measurements", response_model=MeasurementResponse, status_code=201) #
def create_measurement(sensor_id: int, data: MeasurementCreate):

    # Avataan tietokantayhteys
    connection = get_connection()

    try:
        # Aloitetaan kirjoitustransaktio
        connection.execute("BEGIN IMMEDIATE")

        # Haetaan anturin tunniste ja nykyinen toimintatila
        sensor = connection.execute(
            "SELECT id, status FROM sensors WHERE id = ?",
            (sensor_id,)
        ).fetchone()

        # Tarkistetaan anturin olemassaolo
        if sensor is None:
            raise HTTPException(status_code=404, detail="Sensor not found")

        # Virhetilassa olevan anturin mittausta ei hyväksytä
        if sensor["status"] != "normal":
            raise HTTPException(status_code=409, detail="Sensor is in error state")

        # Muodostetaan mittauksen UTC-aikaleima
        timestamp = datetime.now(timezone.utc).isoformat(timespec="microseconds")

        # Tallennetaan lämpötilamittaus tietokantaan
        cursor = connection.execute(
            """
            INSERT INTO measurements (sensor_id, temperature, timestamp)
            VALUES (?, ?, ?)
            """,
            (sensor_id, data.temperature, timestamp)
        )

        # Haetaan uuden mittauksen tunniste
        measurement_id = cursor.lastrowid

        # Tallennetaan muutokset tietokantaan
        connection.commit()

        # Palautetaan tallennetun mittauksen tiedot
        return {
            "id": measurement_id,
            "sensor_id": sensor_id,
            "temperature": data.temperature,
            "timestamp": timestamp
        }

    finally:
        connection.close() # Suljetaan tietokantayhteys lopuksi

# Reitti yksittäisen mittauksen poistamiseen
@router.delete("/measurements/{measurement_id}", status_code=204) 
def delete_measurement(measurement_id: int): # Poistaa yksittäisen mittauksen tunnisteen perusteella

    # Avataan tietokantayhteys
    connection = get_connection()

    try:

        # Poistetaan mittaus tunnisteen perusteella
        cursor = connection.execute( # Suoritetaan SQL-kysely mittauksen poistamiseksi tunnisteen perusteella
            "DELETE FROM measurements WHERE id = ?",
            (measurement_id,)
        )

        # Tarkistetaan, poistettiinko mittaus
        if cursor.rowcount == 0: # Jos mittausta ei löytynyt, heitetään poikkeus
            raise HTTPException( # Heitetään poikkeus, jos mittausta ei löytynyt
                status_code=404, # HTTP-tilakoodi, kun mittausta ei löydy
                detail="Measurement not found"
            )

        # Tallennetaan muutos tietokantaan
        connection.commit()

    finally:
        connection.close() # Suljetaan tietokantayhteys lopuksi