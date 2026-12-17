# Pydantic-mallit tietokantataulujen tietojen validointiin ja käsittelyyn
# Tämä tiedosto sisältää Pydantic-mallit tietokantataulujen tietojen validointiin ja käsittelyyn FastAPI-sovelluksessa
from pydantic import BaseModel, field_validator # Pydantic-mallit ja kenttien validointiin käytettävä field_validator
from decimal import Decimal # Desimaalilukujen käsittelyyn käytettävä luokka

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

# Anturin lähettämän lämpötilamittauksen tietomalli
class MeasurementCreate(BaseModel):
    temperature: float # Lämpötilamittauksen arvo

    #Tarkistetaan lämpötila ennen Pydanticin tyyppimuunnosta
    @field_validator("temperature", mode="before") # Kentän validointi ennen Pydanticin tyyppimuunnosta
    @classmethod # Luokan metodina käytettävä validointifunktio
    def validate_temperature(cls, value): # Validointifunktio lämpötilan tarkistamiseksi ennen Pydanticin tyyppimuunnosta
        
        # Hyväksytään vain numeeriset arvot
        if type(value) not in (int, float): # Tarkistetaan, että arvo on numeerinen (int tai float)
            raise ValueError("Temperature must be a number") # Heitetään poikkeus, jos arvo ei ole numeerinen

        # Muunnetaan arvo desimaaliluvuksi
        number = Decimal(str(value)) # Muunnetaan arvo desimaaliluvuksi

        # Hylätään äärettömät ja epäkelvot lukuarvot
        if not number.is_finite():
            raise ValueError("Invalid temperature")

        # Tarkistetaan yhden desimaalin tarkkuus
        tenths = number * 10

        if tenths != tenths.to_integral_value():
            raise ValueError("Use at most one decimal place")
    
        return float(number)

# Tallennetun lämpötilamittauksen vastausmalli
class MeasurementResponse(BaseModel):
    id: int
    sensor_id: int
    temperature: float
    timestamp: str

# Anturin toimintatilan muuttamisen tietomalli
class SensorStatusUpdate(BaseModel):
    status: str # Anturin uusi toimintatila (esim. "normal" tai "error")

# Anturin tilahistorian vastausmalli
class StatusHistoryResponse(BaseModel):
    id: int
    sensor_id: int
    status: str
    timestamp: str

# Yksittäisen anturin tiedot mittaushistorioineen
class SensorDetailResponse(BaseModel):
    id: int
    block: str
    status: str
    measurements: list[MeasurementResponse]