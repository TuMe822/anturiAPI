# AnturiAPI – Teknologiavalinnat

| Perustieto | Kuvaus |
| --- | --- |
| Projekti | AnturiAPI |
| Tekijä | Tuomas Alanko |
| Päivämäärä | 15.12.2026 |
| Versio | 1.0 |

## 1. Johdanto

Tässä dokumentissa käyn läpi AnturiAPI-projektissa
käytettävät teknologiat ja perustelen lyhyesti,
miksi olen päätynyt käyttämään niitä.

Tavoitteena on pitää toteutus mahdollisimman
yksinkertaisena ja hyödyntää opintojaksolla
opittuja asioita.

## 2. Python

Ohjelmointikielenä käytän Pythonia, koska
tehtävä on suunniteltu toteutettavaksi Pythonilla.

Kehitysympäristössäni on käytössä Python 3.13.5,
joka vastaa tehtävänannossa määriteltyä versiota.

Projektilla on oma virtuaaliympäristö (.venv),
johon asennan tarvittavat Python-kirjastot.

## 3. FastAPI

REST-rajapinnan toteuttamiseen käytän FastAPIa.

FastAPIn avulla pystyn määrittelemään rajapinnan
endpointit, HTTP-metodit sekä vastaanotettavat
ja palautettavat tiedot.

FastAPI muodostaa myös automaattisesti
interaktiivisen API-dokumentaation (Swagger UI),
joka on yksi tehtävänannon vaatimuksista.

Dokumentaation kautta pystyn myös testaamaan
rajapinnan toimintaa selaimella.

## 4. Uvicorn

Uvicorn toimii palvelimena, jonka avulla
FastAPI-sovellus käynnistetään.

Se vastaanottaa asiakkaiden HTTP-pyynnöt
ja välittää ne FastAPI-sovellukselle.

Kehitysvaiheessa palvelinta käytetään
paikallisesti portissa 3000.

## 5. Pydantic

Pydanticia käytän rajapinnan tietomallien
määrittelyyn ja vastaanotettavien tietojen
tarkastamiseen.

Sen avulla voidaan esimerkiksi varmistaa,
että anturin lähettämä lämpötila on numeerinen
arvo ja että pyynnössä on tarvittavat tiedot.

Pydantic asentuu FastAPIn mukana.

## 6. SQLite ja sqlite3

Tietokantana käytän SQLiteä, koska tehtävänannossa
ei ole mahdollisuutta käyttää erillistä
relaatiotietokantapalvelinta.

SQLite tallentaa tiedot paikalliseen
tietokantatiedostoon.

Pythonin sqlite3-moduulin avulla pystyn
suorittamaan SQL-kyselyitä suoraan Python-koodista.

Tietokantaan tallennetaan muun muassa:

- Anturien tiedot.
- Lohkotiedot.
- Lämpötilamittaukset.
- Anturien tilamuutokset.

Tarkempi tietokannan rakenne määritellään
erikseen tietokantasuunnitelmassa.

## 7. JSON ja HTTP

Rajapinnan tiedonsiirto tapahtuu HTTP-protokollan
avulla ja viestit ovat tehtävänannon mukaisesti
JSON-muodossa.

Rajapinnassa käytetään eri HTTP-metodeja
toiminnallisuuden mukaan:

- GET: tietojen hakeminen.
- POST: uuden tiedon lisääminen.
- PATCH: olemassa olevan tiedon osittainen muuttaminen.
- DELETE: tiedon poistaminen.

## 8. Kehitysympäristö

Kehitysympäristönä käytän Visual Studio Codea,
jolla olen SSH-yhteydessä omaan Debian-palvelimeeni
(TinyMonkey).

| Työkalu | Käyttötarkoitus |
| --- | --- |
| VS Code | Ohjelmointi |
| Remote SSH | Etäyhteys kehityspalvelimeen |
| Python | Ohjelman suorittaminen |
| pip | Kirjastojen asentaminen |
| venv | Virtuaaliympäristö |
| REST Client | Rajapinnan testaaminen |
| Markdown | Dokumentointi |
| Mermaid | Kaavioiden piirtäminen |

## 9. Git ja GitHub

Käytän projektissa Git-versionhallintaa,
jotta pystyn seuraamaan ohjelman kehitystä
ja tarvittaessa tarkastelemaan aikaisempia versioita.

Teen committeja sitä mukaa, kun saan
projektin eri kokonaisuuksia valmiiksi.

GitHub toimii projektin etärepositoryna
ja suunniteltuna palautuspaikkana.

Commit-viestit kirjoitan suomeksi.

## 10. Testaus

Rajapinnan toimintaa testaan kehityksen aikana
Swagger UI:n, REST Clientin ja tarvittaessa
curl-komentojen avulla.

Tavoitteena on lisäksi tehdä automaattisia
testejä, joilla voidaan varmistaa rajapinnan
toiminta myös ohjelmakoodin muuttuessa.

Automaattisen testauksen tarkempi toteutustapa
päätetään myöhemmin.

## 11. Teknologioiden yhteistoiminta

```mermaid
flowchart TD
    A["Asiakas / Anturi"]
    B["Uvicorn"]
    C["FastAPI"]
    D["Python"]
    E["sqlite3"]
    F[("SQLite")]

    A <-->|HTTP / JSON| B
    B <--> C
    C <--> D
    D <--> E
    E <--> F

    C --- G["Pydantic"]
    C --- H["Swagger UI"]
```

## 12. Lähteet

- AnturiAPI – alkuperäinen tehtävänanto.
- <https://fastapi.tiangolo.com/>
- <https://docs.python.org/3.13/library/sqlite3.html>

## 14. Lähteet

- AnturiAPI – alkuperäinen tehtävänanto.
- SAMK – Backend-ohjelmointi, opetusmateriaali.
- FastAPI: <https://fastapi.tiangolo.com/>
- FastAPI Query Parameters:
  <https://fastapi.tiangolo.com/tutorial/query-params/>
- FastAPI Response Model:
  <https://fastapi.tiangolo.com/tutorial/response-model/>
