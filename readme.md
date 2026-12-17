# AnturiAPI

SAMK – Backend-ohjelmointi  
Tekijä: Tuomas Alanko  
2026

## Projektista

AnturiAPI on Backend-ohjelmointi-opintojakson harjoitustyö, jossa toteutetaan REST-rajapinta kuvitteellisen tehdashallin lämpötila-antureille.

Rajapinnan kautta voidaan hallita antureita, vastaanottaa lämpötilamittauksia, muuttaa anturien toimintatiloja sekä hakea mittaus- ja tilahistoriaa.

Työssä toteutetaan ainoastaan rajapinta, ei varsinaista käyttöliittymää.

## Käytetyt teknologiat

- Python 3.13
- FastAPI
- Uvicorn
- Pydantic
- SQLite
- Git ja GitHub

Kehitysympäristönä käytin Debian 13 -Linux-palvelinta ja Visual Studio Codea SSH-yhteyden kautta.

## Asennus ja käynnistäminen

Koneella tulee olla asennettuna Python 3.13 ja Git.

Lataa projekti:

```bash
git clone https://github.com/TuMe822/anturiAPI.git
cd anturiAPI
```

Luo virtuaaliympäristö ja aktivoi se:

```bash
python3.13 -m venv .venv
source .venv/bin/activate
```

Asenna tarvittavat kirjastot:

```bash
python -m pip install -r requirements.txt
```

Käynnistä sovellus:

```bash
python -m uvicorn app.main:app --host 127.0.0.1 --port 3000
```

Sovellus on nyt käytettävissä osoitteessa:

<http://localhost:3000>

SQLite-tietokanta ja tarvittavat taulut luodaan automaattisesti sovelluksen käynnistyessä. Erillistä tietokantaohjelmistoa ei tarvitse asentaa.

Sovelluksen voi pysäyttää painamalla terminaalissa Ctrl + C.

## Rajapinnan käyttäminen

Rajapintaa on helpointa käyttää ja testata Swaggerin kautta:

<http://localhost:3000/docs>

Valitse haluamasi toiminto, paina **Try it out**, syötä tarvittavat tiedot ja paina **Execute**.

Ensimmäisellä käynnistyskerralla tietokanta on tyhjä, joten aloita lisäämällä anturi.

Esimerkiksi POST /sensors:

```json
{
    "id": 11,
    "block_name": "A13_13"
}
```

Tämän jälkeen anturille voidaan lähettää lämpötilamittaus.

POST /sensors/11/measurements:

```json
{
    "temperature": 21.5
}
```

Anturin tiedot ja mittaukset saa näkyviin GET /sensors/11 -pyynnöllä.

## Rajapinnan endpointit

| Metodi | Endpoint | Toiminto |
| --- | --- | --- |
| GET | `/` | Sovelluksen tilan tarkistus |
| POST | `/sensors` | Anturin lisääminen |
| GET | `/sensors` | Anturien listaaminen ja suodattaminen |
| GET | `/sensors/{sensor_id}` | Anturin tiedot ja mittaushistoria |
| PATCH | `/sensors/{sensor_id}/block` | Lohkon vaihtaminen |
| PATCH | `/sensors/{sensor_id}/status` | Toimintatilan muuttaminen |
| POST | `/sensors/{sensor_id}/error` | Virheilmoitus |
| GET | `/sensors/{sensor_id}/status-history` | Tilahistoria |
| GET | `/blocks/{block_id}/sensors` | Lohkon anturit ja uusimmat mittaukset |
| POST | `/sensors/{sensor_id}/measurements` | Mittauksen vastaanottaminen |
| DELETE | `/measurements/{measurement_id}` | Mittauksen poistaminen |
| GET | `/errors` | Virhetapahtumien hakeminen |

## Testaus

Testasin rajapinnan toimintoja ohjelmoinnin aikana Swaggerilla, curl-komennoilla ja SQLite-kyselyillä.

Testasin myös projektin lataamisen GitHubista, asentamisen uuteen virtuaaliympäristöön ja sovelluksen käynnistämisen tyhjällä tietokannalla. Asennus ja käynnistäminen onnistuivat.

## Dokumentaatio

Projektin suunnittelusta, toteutuksesta ja omasta oppimisestani kerrotaan tarkemmin seuraavissa dokumenteissa:

- [Tekninen raportti](raportti.md)
- [Vaatimusmäärittely](docs/vaatimusmaarittely.md)
- [Teknologiavalinnat](docs/teknologiavalinnat.md)
- [Tietokantasuunnitelma](docs/tietokantasuunnitelma.md)
- [Rajapintasuunnitelma](docs/rajapintasuunnitelma.md)
