# Lohkojen reitit ja niiden käsittelijät
from fastapi import APIRouter, HTTPException
from app.database import get_connection
from app.models import BlockSensorResponse

# Lohkojen reititin
router = APIRouter(prefix="/blocks", tags=["Blocks"])

# Reitti lohkoon kuuluvien anturien hakemiseen
@router.get("/{block_id}/sensors", response_model=list[BlockSensorResponse])
def get_block_sensors(block_id: int):

    # Avataan tietokantayhteys
    connection = get_connection()

    try:
        # Tarkistetaan, onko lohko olemassa tietokannassa
        block = connection.execute( 
            "SELECT id FROM blocks WHERE id = ?",
            (block_id,)
        ).fetchone()

        # Jos lohkoa ei löydy, palautetaan 404
        if block is None: 
            raise HTTPException(status_code=404, detail="Block not found") 

        # Haetaan lohkon anturit ja niiden mittaukset tietokannasta
        rows = connection.execute(
            """
            SELECT sensors.id, sensors.status, measurements.temperature, measurements.timestamp
            FROM sensors
            LEFT JOIN measurements ON measurements.id = ( 
                SELECT id FROM measurements WHERE sensor_id = sensors.id ORDER BY timestamp DESC, id DESC LIMIT 1
            )
            WHERE sensors.block_id = ?
            """,
            (block_id,)
        ).fetchall()

        # Muodostetaan lista antureista vastauksena
        sensors = []

        # Käydään läpi tietokannasta saadut rivit ja lisätään ne vastauksena palautettavaan listaan
        for row in rows:
            sensors.append(dict(row)) # Lisätään rivi vastauksena palautettavaan listaan
        return sensors # Palautetaan lista antureista vastauksena

    finally: # Suljetaan tietokantayhteys aina lopuksi
        connection.close()