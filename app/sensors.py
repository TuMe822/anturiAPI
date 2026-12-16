# Anturi-reitit ja niiden käsittelijät FastAPI-sovelluksessa (Sensor-taulu)
from fastapi import APIRouter, HTTPException
from app.database import get_connection
from app.models import SensorCreate, SensorResponse

# Anturien reititin ja sen käsittelijätFastAPI-sovelluksessa
router = APIRouter(prefix="/sensors", tags=["Sensors"])

# Reitti uuden anturin luomiseen tietokantaan
@router.post("", response_model=SensorResponse, status_code=201) 
def create_sensor(sensor: SensorCreate): # Luo uuden anturin tietokantaan

    # Tarkistetaan syötetyt tiedot
    block_name = sensor.block_name.strip() # Poistetaan mahdolliset ylimääräiset välilyönnit lohkon nimestä

    if sensor.id <= 0 or not block_name: # Tarkistetaan, että anturin ID on positiivinen ja lohkon nimi ei ole tyhjä
        raise HTTPException(status_code=400, detail="Invalid sensor ID or block name") # Heitetään poikkeus, jos syötetyt tiedot ovat virheelliset

    connection = get_connection() # Haetaan tietokantayhteys

    try: 
        # Tarkisteaan, onko anturi jo olemassa tietokannassa
        existing_sensor = connection.execute( # Suoritetaan SQL-kysely anturin olemassaolon tarkistamiseksi
            "SELECT id FROM sensors WHERE id = ?", # SQL-kysely anturin olemassaolon tarkistamiseksi
            (sensor.id,) # Parametri SQL-kyselyyn anturin ID:n tarkistamiseksi
        ).fetchone() # Haetaan ensimmäinen tulos, jos anturi löytyy tietokannasta

        # Jos anturi löytyy tietokannasta, heitetään poikkeus
        if existing_sensor is not None:
            raise HTTPException(status_code=409, detail="Sensor already exists") 

        # Luodaan lohko, jos sitä ei vielä ole tietokannassa
        connection.execute(
            "INSERT OR IGNORE INTO blocks (name) VALUES (?)", # SQL-kysely lohkon luomiseksi, jos sitä ei vielä ole tietokannassa
            (block_name,) # Parametri SQL-kyselyyn lohkon nimen tarkistamiseksi
        )

        # Haetaan lohkon ID tietokannasta
        block = connection.execute( # 
            "SELECT id FROM blocks WHERE name = ?", # SQL-kysely lohkon ID:n hakemiseksi nimen perusteella
            (block_name,) # Parametri SQL-kyselyyn lohkon nimen tarkistamiseksi
        ).fetchone() # Haetaan ensimmäinen tulos, jos lohko löytyy tietokannasta

        # Lisätään uusi anturi tietokantaan
        connection.execute(
            """
            INSERT INTO sensors (id, block_id, status) VALUES (?, ?, ?) 
            """, # SQL-kysely anturin lisäämiseksi tietokantaan
            (sensor.id, block["id"], "normal") # Parametrit SQL-kyselyyn anturin ID:n ja lohkon ID:n tarkistamiseksi
        )

        connection.commit() # Tallennetaan muutokset tietokantaan

        # Palautetaan luodun anturin tiedot vastauksena
        return {
            "id": sensor.id,
            "block": block_name,
            "status": "normal" 
        }

    finally:
        connection.close() # Suljetaan tietokantayhteys lopuksi

# Reitti anturien listaamiseen ja suodattamiseen 
@router.get("", response_model=list[SensorResponse]) # Reitti anturien listaamiseen ja suodattamiseen tilan perusteella
def list_sensors(status: str | None = None): # Listaa kaikki anturit tai suodattaa ne tilan perusteella

    # Tarkistetaan mahdollinen toimintatilan suodatin
    if status is not None and status not in ["normal", "error"]:
        raise HTTPException(status_code=400, detail="Invalid sensor status")

    # Avataan tietokantayhteys
    connection = get_connection() # Haetaan tietokantayhteys
    try:

        # Muodostetaan SQL-kysely anturien ja lohkojen tietojen hakemiseksi
        query = """
            SELECT sensors.id, blocks.name AS block, sensors.status
            FROM sensors
            JOIN blocks ON sensors.block_id = blocks.id
        """

        # Suodatetaan anturit tarvittaessa toimintatilan perusteella
        if status is not None: # Jos toimintatilan suodatin on asetettu, lisätään se SQL-kyselyyn
            query += " WHERE sensors.status = ?" # Lisätään suodatus SQL-kyselyyn toimintatilan perusteella
            rows = connection.execute(query, (status,)).fetchall() # Suoritetaan SQL-kysely ja haetaan kaikki rivit suodatetulla tilalla
        else: # Jos toimintatilan suodinta ei ole asetettu, haetaan kaikki anturit
            rows = connection.execute(query).fetchall() # Suoritetaan SQL-kysely ja haetaan kaikki rivit ilman suodatusta

        # Muodostetaan lista antureista vastauksena
        sensors = []
        for row in rows: # Käydään läpi kaikki haetut rivit
            sensors.append(dict(row)) # Lisätään haettu rivi anturilistaan
        return sensors # Palautetaan muodostettu anturilista vastauksena

    finally:
        connection.close() # Suljetaan tietokantayhteys lopuksi 

# Reitti yksittäisen anturin hakemiseksi ID:n perusteella
@router.get("/{sensor_id}", response_model=SensorResponse) # Reitti yksittäisen anturin hakemiseksi ID:n perusteella
def get_sensor(sensor_id: int): # Hakee anturin ID:n perusteella

    # Avataan tietokantayhteys
    connection = get_connection() # Haetaan tietokantayhteys
    
    try:

        # Suoritetaan SQL-kysely anturin ja lohkon tietojen hakemiseksi ID:n perusteella
        row = connection.execute(
            """
            SELECT sensors.id, blocks.name AS block, sensors.status
            FROM sensors
            JOIN blocks ON sensors.block_id = blocks.id
            WHERE sensors.id = ?
            """,
            (sensor_id,)
        ).fetchone() # Haetaan ensimmäinen tulos

        # Tarkistetaan, löytyikö anturi tietokannasta
        if row is None: # Jos anturia ei löydy, palautetaan 404
            raise HTTPException(status_code=404, detail="Sensor not found")

        return dict(row) # Palautetaan haettu anturi vastauksena

    finally:
        connection.close() # Suljetaan tietokantayhteys lopuksi