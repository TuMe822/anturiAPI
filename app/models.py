# Pydantic-mallit tietokantataulujen tietojen validointiin ja käsittelyyn
# Mallit vastaavat tietokantatauluja: Block, Sensor, Measurement, StatusHistory
from pydantic import BaseModel

# Uuden anturin rekisteröinti tietokantaan (Sensor-taulu)
class SensorCreate(BaseModel):
    id: int
    block_name: str

# Anturin tietojen palauttaminen (Sensor-taulu)
class SensorResponse(BaseModel): #
    id: int
    block: str
    status: str

# Lohkoon kuuluvan anturin vastausmalli
class BlockSensorResponse(BaseModel): # Malli lohkoon kuuluvan anturin tietojen palauttamiseen
    id: int
    status: str
    temperature: float | None
    timestamp: str | None

 # Anturin lohkon muuttamisen tietomalli
class SensorBlockUpdate(BaseModel):
    block_name: str