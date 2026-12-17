# Anturi-reitit ja niiden käsittelijät FastAPI-sovelluksessa (Sensor-taulu)
from fastapi import APIRouter, HTTPException # FastAPI:n reititin ja poikkeusten käsittely käyttöön
from app.database import get_connection # Tietokantayhteyden hakemiseen käytettävä funktio
from app.models import SensorCreate, SensorResponse, SensorBlockUpdate, SensorStatusUpdate, StatusHistoryResponse # Mallit anturin luomiseen, tietojen palauttamiseen, lohkon päivittämiseen, anturin tilan muuttamiseen ja tilahistorian palauttamiseen
from datetime import datetime, timezone # Käytetään UTC-aikaleiman muodostamiseen
from app.models import SensorDetailResponse # Malli yksittäisen anturin tietojen palauttamiseen mittaushistorioineen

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
        # Aloitetaan kirjoitustransaktio
        connection.execute("BEGIN IMMEDIATE")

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

# Reitti yksittäisen anturin ja sen mittaushistorian hakemiseen
@router.get("/{sensor_id}", response_model=SensorDetailResponse)
def get_sensor(
    sensor_id: int, start: datetime | None = None, end: datetime | None = None ): # Hakee yksittäisen anturin tiedot ja mittaushistorian aikavälillä, jos se on annettu

    # Tarkistetaan, että aikavälin molemmat rajat on annettu
    if (start is None) != (end is None): # Jos vain toinen aikaraja on annettu, heitetään poikkeus
        raise HTTPException(
            status_code=400,
            detail="Provide both start and end"
        )

    # Tarkistetaan mahdollinen aikaväli
    if start is not None and end is not None:

        # Aikaleimojen pitää sisältää aikavyöhyke
        if start.utcoffset() is None or end.utcoffset() is None: # Jos jommankumman aikaleiman aikavyöhyke puuttuu, heitetään poikkeus
            raise HTTPException(
                status_code=400,
                detail="Timestamps must include a timezone"
            )

        # Aloitusaika ei saa olla lopetusajan jälkeen
        if start > end: # Jos aloitusaika on lopetusaikaa myöhemmin, heitetään poikkeus
            raise HTTPException(
                status_code=400,
                detail="Start must not be after end"
            )

        # Muunnetaan aikarajat tietokannan käyttämään UTC-muotoon
        start_text = start.astimezone(timezone.utc).isoformat(
            timespec="microseconds"
        )
        end_text = end.astimezone(timezone.utc).isoformat(
            timespec="microseconds"
        )

    # Avataan tietokantayhteys
    connection = get_connection()

    try:
        # Aloitetaan lukutransaktio
        connection.execute("BEGIN")

        # Haetaan anturin perustiedot
        sensor = connection.execute(
            """
            SELECT sensors.id, blocks.name AS block, sensors.status
            FROM sensors
            JOIN blocks ON sensors.block_id = blocks.id
            WHERE sensors.id = ?
            """,
            (sensor_id,)
        ).fetchone()

        # Tarkistetaan anturin olemassaolo
        if sensor is None:
            raise HTTPException(
                status_code=404,
                detail="Sensor not found"
            )

        # Haetaan mittaukset annetulta aikaväliltä
        if start is not None and end is not None:

            rows = connection.execute(
                """
                SELECT id, sensor_id, temperature, timestamp
                FROM measurements
                WHERE sensor_id = ?
                AND timestamp >= ?
                AND timestamp <= ?
                ORDER BY timestamp DESC, id DESC
                """,
                (sensor_id, start_text, end_text)
            ).fetchall()

        else:

            # Ilman aikaväliä haetaan 10 uusinta mittausta
            rows = connection.execute(
                """
                SELECT id, sensor_id, temperature, timestamp
                FROM measurements
                WHERE sensor_id = ?
                ORDER BY timestamp DESC, id DESC
                LIMIT 10
                """,
                (sensor_id,)
            ).fetchall()

        # Muodostetaan mittauslista
        measurements = []

        for row in rows:
            measurements.append(dict(row))

        # Palautetaan anturin tiedot ja mittaukset
        return {
            "id": sensor["id"],
            "block": sensor["block"],
            "status": sensor["status"],
            "measurements": measurements
        }

    finally:
        connection.close()


# Reitti anturin lohkon muuttamiseen
@router.patch("/{sensor_id}/block", response_model=SensorResponse)
def update_sensor_block(sensor_id: int, data: SensorBlockUpdate):

    # Tarkistetaan uuden lohkon nimi
    block_name = data.block_name.strip()

    if not block_name:
        raise HTTPException(status_code=400, detail="Invalid block name")

    # Avataan tietokantayhteys
    connection = get_connection()

    try:
        # Aloitetaan kirjoitustransaktio
        connection.execute("BEGIN IMMEDIATE")

        # Haetaan anturin nykyiset tiedot tietokannasta
        sensor = connection.execute( 
            "SELECT block_id, status FROM sensors WHERE id = ?",
            (sensor_id,)
        ).fetchone()

        if sensor is None: # Jos anturia ei löydy, palautetaan 404
            raise HTTPException(status_code=404, detail="Sensor not found")

        old_block_id = sensor["block_id"] # Tallennetaan anturin nykyinen lohkon tunniste myöhempää tarkistusta varten

        # Luodaan uusi lohko tarvittaessa
        connection.execute(
            "INSERT OR IGNORE INTO blocks (name) VALUES (?)",
            (block_name,) # Parametri uuden lohkon nimen lisäämiseen tietokantaan
        )

        # Haetaan uuden lohkon tunniste
        block = connection.execute( 
            "SELECT id FROM blocks WHERE name = ?",
            (block_name,) # Parametri haettavan lohkon nimen perusteella
        ).fetchone() # Haetaan ensimmäinen rivi tuloksista, joka sisältää uuden lohkon tunnisteen

        # Päivitetään anturin lohko
        connection.execute(
            "UPDATE sensors SET block_id = ? WHERE id = ?",
            (block["id"], sensor_id) # Parametrit anturin lohkon päivittämiseen tietokantaan
        )

        # Tarkistetaan vanhan lohkon anturien lukumäärä
        count = connection.execute(
            "SELECT COUNT(*) FROM sensors WHERE block_id = ?",
            (old_block_id,)
        ).fetchone()[0] # Haetaan vanhan lohkon anturien lukumäärä

        # Poistetaan vanha lohko, jos se jäi tyhjäksi
        if count == 0: # Jos vanhassa lohkossa ei ole enää antureita, poistetaan se tietokannasta
            connection.execute( # Poistetaan vanha lohko tietokannasta, jos se on tyhjä
                "DELETE FROM blocks WHERE id = ?",
                (old_block_id,) # Parametri poistettavan lohkon tunniste
            )

        connection.commit() # Tallennetaan muutokset tietokantaan

        return { # Palautetaan päivitetyn anturin tiedot
            "id": sensor_id, # Päivitetyn anturin tunniste
            "block": block_name, # Päivitetyn anturin lohkon nimi
            "status": sensor["status"] # Päivitetyn anturin tila
        }

    finally: # Suljetaan tietokantayhteys riippumatta siitä, onnistuiko päivitys vai ei
        connection.close()

# Reitti anturin toimintatilan muuttamiseen
@router.patch("/{sensor_id}/status", response_model=SensorResponse)
def update_sensor_status(sensor_id: int, data: SensorStatusUpdate):

    # Tarkistetaan, että toimintatila on sallittu
    if data.status not in ["normal", "error"]:
        raise HTTPException(status_code=400, detail="Invalid sensor status")

    # Avataan tietokantayhteys
    connection = get_connection()

    try:
        # Aloitetaan kirjoitustransaktio
        connection.execute("BEGIN IMMEDIATE")

        # Haetaan anturin nykyiset tiedot
        sensor = connection.execute(
            """
            SELECT sensors.id, blocks.name AS block, sensors.status
            FROM sensors
            JOIN blocks ON sensors.block_id = blocks.id
            WHERE sensors.id = ?
            """,
            (sensor_id,)
        ).fetchone()

        # Tarkistetaan anturin olemassaolo
        if sensor is None:
            raise HTTPException(status_code=404, detail="Sensor not found")

        # Päivitetään tila vain, jos se muuttuu
        if sensor["status"] != data.status:

            # Muodostetaan tilamuutoksen UTC-aikaleima
            timestamp = datetime.now(timezone.utc).isoformat(timespec="microseconds")

            # Päivitetään anturin toimintatila
            connection.execute(
                "UPDATE sensors SET status = ? WHERE id = ?",
                (data.status, sensor_id)
            )

            # Tallennetaan tilamuutos historiaan
            connection.execute(
                """
                INSERT INTO status_history (sensor_id, status, timestamp)
                VALUES (?, ?, ?)
                """,
                (sensor_id, data.status, timestamp)
            )

        # Tallennetaan muutokset tietokantaan
        connection.commit()

        # Palautetaan anturin päivitetyt tiedot
        return {
            "id": sensor_id,
            "block": sensor["block"],
            "status": data.status
        }

    finally:
        connection.close()

# Reitti anturin virheilmoituksen vastaanottamiseen
@router.post("/{sensor_id}/error", response_model=SensorResponse)
def report_sensor_error(sensor_id: int):

    # Muodostetaan virhetilan tietomalli
    data = SensorStatusUpdate(status="error")

    # Hyödynnetään olemassa olevaa tilanmuutosfunktiota
    return update_sensor_status(sensor_id, data)

# Reitti anturin tilahistorian hakemiseen
@router.get("/{sensor_id}/status-history", response_model=list[StatusHistoryResponse])
def get_status_history(sensor_id: int): # Hakee anturin tilahistorian tietokannasta ja palauttaa sen listana

    # Avataan tietokantayhteys
    connection = get_connection()

    try:
        # Tarkistetaan anturin olemassaolo
        sensor = connection.execute(
            "SELECT id FROM sensors WHERE id = ?",
            (sensor_id,)
        ).fetchone()

        if sensor is None:
            raise HTTPException(status_code=404, detail="Sensor not found")

        # Haetaan anturin kaikki tilamuutokset
        rows = connection.execute(
            """
            SELECT id, sensor_id, status, timestamp
            FROM status_history
            WHERE sensor_id = ?
            ORDER BY timestamp ASC, id ASC
            """,
            (sensor_id,)
        ).fetchall()

        # Muodostetaan tilahistorialista
        history = []

        for row in rows: # Käydään läpi kaikki haetut tilamuutokset ja lisätään ne historialogiin
            history.append(dict(row)) # Lisätään rivi historialogiin

        return history

    finally:
        connection.close() # Suljetaan tietokantayhteys
