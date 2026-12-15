
# AnturiAPI – Rajapintasuunnitelma

| Perustieto | Kuvaus |
| --- | --- |
| Projekti | AnturiAPI |
| Tekijä | Tuomas Alanko |
| Päivämäärä | 15.12.2026 |
| Versio | 1.0 |

## 1. Johdanto

Tässä dokumentissa suunnittelen AnturiAPI:n
endpointit, HTTP-metodit sekä rajapinnan
vastaanottamien ja palauttamien tietojen rakenteet.

Rajapinnan suunnittelu perustuu tehtävänantoon
ja aikaisemmin tehtyyn vaatimusmäärittelyyn.

## 2. HTTP-metodit

Rajapinnassa käytän seuraavia HTTP-metodeja:

| Metodi | Käyttötarkoitus |
| --- | --- |
| GET | Tietojen hakeminen |
| POST | Uuden tiedon lisääminen |
| PATCH | Olemassa olevan tiedon muuttaminen |
| DELETE | Tiedon poistaminen |

## 3. Endpointit

| Metodi | Endpoint | Kuvaus |
| --- | --- | --- |
| POST | /sensors | Lisää uusi anturi |
| GET | /sensors | Listaa anturit ja suodata tilan mukaan |
| GET | /sensors/{id} | Hae anturin tiedot ja mittaukset |
| GET | /blocks/{id}/sensors | Hae lohkon anturit ja viimeisimmät mittaukset |
| PATCH | /sensors/{id}/block | Vaihda anturin lohkoa |
| PATCH | /sensors/{id}/status | Muuta anturin toimintatilaa |
| POST | /sensors/{id}/measurements | Vastaanota lämpötilamittaus |
| POST | /sensors/{id}/error | Vastaanota virheilmoitus |
| GET | /sensors/{id}/status-history | Hae anturin tilahistoria |
| GET | /errors | Hae virhetilanteiden ajankohdat |
| DELETE | /measurements/{id} | Poista yksittäinen mittaus |

## 4. JSON-viestit

Rajapinnan viestit välitetään JSON-muodossa.

### 4.1 Anturin lisääminen

POST /sensors

```json
{
    "id": 11,
    "block_name": "A13_13"
}
```

Uuden anturin oletustilaksi asetetaan normal.

Jos lohkoa ei vielä ole, luodaan se samalla.

### 4.2 Lämpötilamittaus

POST /sensors/11/measurements

```json
{
    "temperature": 21.4
}
```

Palvelin lisää mittaukselle aikaleiman
vastaanoton yhteydessä.

Ennen tallentamista tarkastetaan anturin
olemassaolo, toimintatila ja lämpötila-arvo.

### 4.3 Anturin tilan muuttaminen

PATCH /sensors/11/status

```json
{
    "status": "normal"
}
```

Anturin toimintatila päivitetään ja
toteutunut tilamuutos tallennetaan tilahistoriaan.

### 4.4 Anturin lohkon muuttaminen

PATCH /sensors/11/block

```json
{
    "block_name": "B1_2"
}
```

Anturin tiedot päivitetään vastaamaan
uutta lohkoa.

### 4.5 Virheilmoitus

POST /sensors/11/error

Anturin tunniste saadaan URL-polusta.
Erillistä JSON-runkoa ei tässä pyynnössä tarvita.

Anturin tila muutetaan virhetilaan ja
tilamuutos tallennetaan tilahistoriaan.

### 4.6 Esimerkki anturin tietojen palauttamisesta

GET /sensors/11

```json
{
    "id": 11,
    "block": "A13_13",
    "status": "normal",
    "measurements": [
        {
            "id": 1,
            "temperature": 21.4,
            "timestamp": "2026-12-15T15:30:00Z"
        }
    ]
}
```

Tarkemmat tietomallit määritellään
ohjelmoinnin yhteydessä.

## 5. Tietojen hakeminen

Anturin tietoja haettaessa palautetaan
oletuksena 10 uusinta mittaustulosta.W

Mittauksia voidaan hakea myös halutulta
aikaväliltä käyttämällä start- ja end-parametreja.

Antureita voidaan suodattaa niiden nykyisen
toimintatilan perusteella status-parametrilla.

## 6. Lohkojen käsittely

Jos anturia lisättäessä tai siirrettäessä
kohdelohkoa ei vielä ole, luodaan se samalla.

Jos vanhaan lohkoon ei siirron jälkeen jää
yhtään anturia, poistetaan tyhjä lohko.

Näin lohkoihin jää aina vähintään yksi anturi.

## 7. HTTP-statuskoodit

| Koodi | Merkitys |
| --- | --- |
| 200 | Pyyntö onnistui |
| 201 | Uusi tieto luotu |
| 400 | Virheellinen pyyntö |
| 404 | Tietoa ei löydy |
| 409 | Ristiriita nykyisen tilan kanssa |
| 422 | Virheellinen syöte |
| 500 | Palvelimen sisäinen virhe |

## 8. Mittauksen vastaanottaminen

```mermaid
flowchart TD
    A["Anturi lähettää mittauksen"]
    B{"Onko syöte kelvollinen?"}
    C{"Löytyykö anturi?"}
    D{"Onko anturi normaalitilassa?"}
    E["Tallenna mittaus"]
    F["201 Created"]

    A --> B
    B -->|Kyllä| C
    B -->|Ei| G["422"]
    C -->|Kyllä| D
    C -->|Ei| H["404"]
    D -->|Kyllä| E
    D -->|Ei| I["409"]
    E --> F
```

## 9. Rajapinnan dokumentaatio

FastAPIn muodostamaa Swagger UI -dokumentaatiota
käytetään rajapinnan dokumentointiin ja testaamiseen.

Dokumentaatio tulee löytymään osoitteesta:

<http://127.0.0.1:3000/docs>

## 10. Lähteet

- AnturiAPI – alkuperäinen tehtävänanto.
- <https://fastapi.tiangolo.com/>
