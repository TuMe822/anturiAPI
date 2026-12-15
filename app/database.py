# SQLite-moduuli käyttöön tietokantayhteyksien hallintaan
import sqlite3

# Tietokantatiedoston nimi
DATABASE_NAME = "anturiapi.db"

# Yhteyden luonti tietokantaan
def get_connection(): # Tietokantayhteyden luontifunktio SQLite:lle
    connection = sqlite3.connect(DATABASE_NAME) # Yhteyden luonti tietokantaan
    connection.row_factory = sqlite3.Row # Sarakkeiden käsittely nimien mukaan (sqlite3.Row -> sensor["sarake_nimi"] vs. ilman -> sensor[index])
    connection.execute("PRAGMA foreign_keys = ON") # Ottaa viiteavainten tarkistuksen käyttöön
    return connection 

def init_database(): # Tietokannan alustaminen
    connection = get_connection() # Luodaan tietokantayhteys

    # Luodaan tietokantataulut, jos niitä ei vielä ole olemassa 
    # Luodaan blocks-taulu, jos sitä ei vielä ole olemassa primary key -sarakkeineen ja uniikilla nimellä
    # Luodaan sensors-taulu, jos sitä ei vielä ole olemassa foreign key -sarakkeineen viittaamaan blocks-tauluun
    # Luodaan measurements-taulu, jos sitä ei vielä ole olemassa foreign key -sarakkeineen viittaamaan sensors-tauluun
    # Luodaan status_history-taulu, jos sitä ei vielä ole olemassa foreign key -sarakkeineen viittaamaan sensors-tauluun
    connection.executescript(""" 
    CREATE TABLE IF NOT EXISTS blocks ( 
        id INTEGER PRIMARY KEY,
        name TEXT NOT NULL UNIQUE
    );
   
    CREATE TABLE IF NOT EXISTS sensors (
        id INTEGER PRIMARY KEY,
        block_id INTEGER NOT NULL,
        status TEXT NOT NULL DEFAULT 'normal',
            CHECK (status IN ('normal', 'error')),
        FOREIGN KEY (block_id) REFERENCES blocks(id)
    );
    
    CREATE TABLE IF NOT EXISTS measurements (
        id INTEGER PRIMARY KEY,
        sensor_id INTEGER NOT NULL,
        temperature REAL NOT NULL,
        timestamp TEXT NOT NULL,
        FOREIGN KEY (sensor_id) REFERENCES sensors(id)
    );

    CREATE TABLE IF NOT EXISTS status_history (
        id INTEGER PRIMARY KEY,
        sensor_id INTEGER NOT NULL,
        status TEXT NOT NULL
            CHECK (status IN ('normal', 'error')),
        timestamp TEXT NOT NULL,
        FOREIGN KEY (sensor_id) REFERENCES sensors(id)
    );
    """)    
    connection.commit()
    connection.close()