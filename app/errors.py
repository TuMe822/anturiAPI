# Virhetapahtumien reitit ja käsittelijät
from fastapi import APIRouter # FastAPI:n reitittimen luontiin käytettävä luokka
from app.database import get_connection # Tietokantayhteyden luontiin käytettävä funktio
from app.models import StatusHistoryResponse # Pydantic-malli anturin tilahistorian tietojen palauttamiseen

# Virhetapahtumien reititin
router = APIRouter(prefix="/errors", tags=["Errors"])


# Reitti kaikkien virhetapahtumien hakemiseen
@router.get("", response_model=list[StatusHistoryResponse]) 
def list_errors(): # Hakee kaikki virhetapahtumat tietokannasta ja palauttaa ne listana

    # Avataan tietokantayhteys
    connection = get_connection()

    try:
        # Haetaan kaikki virhetilaan siirtymiset
        rows = connection.execute(
            """
            SELECT id, sensor_id, status, timestamp
            FROM status_history
            WHERE status = ?
            ORDER BY timestamp ASC, id ASC
            """,
            ("error",)
        ).fetchall()

        # Muodostetaan lista virhetapahtumista
        errors = []

        for row in rows: # Käydään läpi kaikki haetut virhetapahtumat ja lisätään ne listaan
            errors.append(dict(row)) # Lisätään rivi virhetapahtumalistaan

        return errors # Palautetaan lista virhetapahtumista

    finally:
        connection.close() # Suljetaan tietokantayhteys