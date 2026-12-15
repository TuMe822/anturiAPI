
# AnturiAPI – Tietokantasuunnitelma

| Perustieto | Kuvaus |
| --- | --- |
| Projekti | AnturiAPI |
| Tekijä | Tuomas Alanko |
| Päivämäärä | 15.12.2026 |
| Versio | 1.0 |

## 1. Johdanto

Tietokantana käytän SQLiteä, johon tallennetaan
anturien tiedot, lohkot, lämpötilamittaukset
ja anturien tilamuutokset.

Jaan tiedot neljään eri tauluun, jotta
anturien perustiedot, mittaukset ja
tilahistoria voidaan käsitellä erikseen.

## 2. Tietokantataulut

### 2.1 blocks

Blocks-taulu sisältää tehdashallin lohkot.

| Kenttä | Tietotyyppi | Kuvaus |
| --- | --- | --- |
| id | INTEGER | Lohkon pääavain |
| name | TEXT | Lohkon yksilöllinen nimi |

### 2.2 sensors

Sensors-taulu sisältää anturien perustiedot.
Jokainen anturi kuuluu yhteen lohkoon.

| Kenttä | Tietotyyppi | Kuvaus |
| --- | --- | --- |
| id | INTEGER | Anturin yksilöllinen tunniste |
| block_id | INTEGER | Viite lohkotauluun |
| status | TEXT | Anturin nykyinen toimintatila |

Anturilla voi olla kaksi toimintatilaa:

- normal: normaali toimintatila.
- error: virhetila.

Anturin lohkoa voidaan vaihtaa muuttamalla
block_id-kentän arvoa.

### 2.3 measurements

Measurements-tauluun tallennetaan anturien
lähettämät lämpötilamittaukset.

| Kenttä | Tietotyyppi | Kuvaus |
| --- | --- | --- |
| id | INTEGER | Mittauksen pääavain |
| sensor_id | INTEGER | Viite anturitauluun |
| temperature | REAL | Lämpötila Celsius-asteina |
| timestamp | TEXT | Mittauksen aikaleima |

Mittaukset tallennetaan omaan tauluunsa,
koska yhdellä anturilla voi olla useita
mittaustuloksia.

### 2.4 status_history

Status_history-tauluun tallennetaan
anturien tilamuutokset aikaleimoineen.

| Kenttä | Tietotyyppi | Kuvaus |
| --- | --- | --- |
| id | INTEGER | Tilatapahtuman pääavain |
| sensor_id | INTEGER | Viite anturitauluun |
| status | TEXT | Anturin uusi toimintatila |
| timestamp | TEXT | Tilamuutoksen aikaleima |

Tilahistorian avulla voidaan tarkastella
aikaisempia virhetilanteita ja niiden
esiintymisajankohtia.

## 3. Taulujen väliset suhteet

- Yhdessä lohkossa voi olla useita antureita.
- Anturi kuuluu aina yhteen lohkoon.
- Yhdellä anturilla voi olla useita mittauksia.
- Yhdellä anturilla voi olla useita tilamuutoksia.

Taulut yhdistetään toisiinsa pääavainten
ja viiteavainten avulla.

## 4. ER-kaavio

```mermaid
erDiagram
    BLOCKS ||--|{ SENSORS : contains
    SENSORS ||--o{ MEASUREMENTS : produces
    SENSORS ||--o{ STATUS_HISTORY : has

    BLOCKS {
        INTEGER id PK
        TEXT name UK
    }

    SENSORS {
        INTEGER id PK
        INTEGER block_id FK
        TEXT status
    }

    MEASUREMENTS {
        INTEGER id PK
        INTEGER sensor_id FK
        REAL temperature
        TEXT timestamp
    }

    STATUS_HISTORY {
        INTEGER id PK
        INTEGER sensor_id FK
        TEXT status
        TEXT timestamp
    }
```

## 5. Aikaleimat ja lämpötilat

Aikaleimat tallennetaan ISO 8601 -muodossa
UTC-aikana. Tällä helpotetaan mittausten
hakemista eri aikaväleiltä.

Lämpötilat tallennetaan Celsius-asteina
yhden desimaalin tarkkuudella.

Lämpötila-arvot tarkastetaan ennen niiden
tallentamista tietokantaan.

## 6. Tietojen eheys

Tietokannassa käytetään pääavaimia ja
viiteavaimia, jotta mittaukset ja
tilamuutokset liittyvät oikeisiin antureihin.

Ohjelmassa tarkastetaan myös, että
anturien tunnisteet ovat yksilöllisiä
ja anturi kuuluu aina lohkoon.

Lohkojen käsittelyssä huomioidaan vaatimus,
jonka mukaan lohkossa on vähintään yksi anturi.

Virhetilassa olevan anturin mittauksia
ei hyväksytä tallennettavaksi.

## 7. Lähteet

- AnturiAPI – alkuperäinen tehtävänanto.
- <https://docs.python.org/3.13/library/sqlite3.html>
