
# AnturiAPI – Vaatimusmäärittely

| Perustieto | Kuvaus |
| --- | --- |
| Projekti | AnturiAPI |
| Oppilaitos | SAMK |
| Opintojakso | Backend-ohjelmointi |
| Tekijä | Tuomas Alanko |
| Päivämäärä | 15.12.2026 |
| Versio | 1.0 |

## 1. Johdanto

Tämä dokumentti määrittelee AnturiAPI-projektin
toiminnalliset ja tekniset vaatimukset sekä
järjestelmän toimintaa ohjaavat säännöt.

Vaatimusmäärittely perustuu opintojakson
alkuperäiseen anturiAPI-spec.pdf-tehtävänantoon.

Dokumenttia hyödynnetään järjestelmän suunnittelussa,
toteutuksessa, testauksessa ja lopputarkastuksessa.

## 2. Projektin tavoite

Projektin tavoitteena on suunnitella ja toteuttaa
REST API kuvitteellisen tehdashallin
lämpötila-anturidatan keräämiseen, tallentamiseen,
hallintaan ja hakemiseen.

Järjestelmän tulee mahdollistaa anturien hallinta
sekä tarjota tarvittavat tiedot myöhemmin
toteutettavien käyttöliittymien käyttöön.

## 3. Projektin rajaus

### 3.1 Projektiin kuuluvat

- REST API
- SQLite-tietokanta
- Anturien hallinta
- Lämpötilamittausten vastaanotto
- Anturien tilamuutosten käsittely
- Mittaustietojen hakeminen
- Virhehistorian hakeminen
- Interaktiivinen API-dokumentaatio
- Asennus- ja käyttöohjeet
- Tekninen raportti

### 3.2 Projektiin eivät kuulu

- Raspberry Pi -laitteiden toteuttaminen
- Anturien laiteohjelmistot
- Web-käyttöliittymä
- Mobiilisovellus
- Käyttäjähallinta
- Käyttöoikeuksien hallinta

## 4. Toiminnalliset vaatimukset

Toiminnalliset vaatimukset (Functional Requirements,
FR) määrittelevät, mitä järjestelmällä tulee
pystyä tekemään.

| ID | Vaatimus |
| --- | --- |
| FR-01 | Vastaanottaa anturin lämpötilamittaus |
| FR-02 | Vastaanottaa anturin virheilmoitus |
| FR-03 | Lisätä uusi anturi järjestelmään |
| FR-04 | Muuttaa anturin toimintatilaa |
| FR-05 | Muuttaa anturin lohkoa |
| FR-06 | Poistaa yksittäinen mittaustulos |
| FR-07 | Listata kaikki anturit tunnisteineen, lohkoineen ja tiloineen |
| FR-08 | Listata lohkon anturit, niiden tilat sekä viimeisimmät mittaukset aikaleimoineen |
| FR-09 | Hakea yksittäisen anturin tunniste, lohko, tila ja mittaukset aikaleimoineen |
| FR-10 | Palauttaa oletuksena 10 uusinta mittaustulosta |
| FR-11 | Hakea anturin mittaukset määritellyltä aikaväliltä |
| FR-12 | Hakea anturin tilamuutokset ajankohtineen |
| FR-13 | Hakea anturit nykyisen toimintatilan perusteella tunnisteineen, lohkoineen ja tiloineen |
| FR-14 | Tarjota virhetilanteiden esiintymisajankohdat graafista esittämistä varten |

## 5. Liiketoimintasäännöt

Liiketoimintasäännöt (Business Rules, BR)
määrittelevät järjestelmän toimintaa ohjaavat ehdot.

| ID | Sääntö |
| --- | --- |
| BR-01 | Jokaisella anturilla on yksilöllinen tunniste |
| BR-02 | Jokainen anturi kuuluu yhteen lohkoon |
| BR-03 | Jokaisessa lohkossa on vähintään yksi anturi |
| BR-04 | Lämpötilat ilmoitetaan Celsius-asteina |
| BR-05 | Lämpötilan tarkkuus on yksi desimaali |
| BR-06 | Virhetilassa oleva anturi ei lähetä lämpötilamittauksia |
| BR-07 | Virhetilasta palauttaminen tapahtuu ohjelmallisesti ulkopuolisen toimijan toimesta |
| BR-08 | Anturien tilamuutosten ajankohdat tallennetaan |
| BR-09 | Anturi ei itse tiedä, mihin lohkoon se kuuluu |
| BR-10 | Anturi ilmoittaa yleisestä virheestä ilman tarkempaa virheluokitusta |

## 6. Tekniset vaatimukset

Tekniset vaatimukset (Technical Requirements, TR)
määrittelevät toteutukseen liittyvät vaatimukset
ja arviointikriteerit.

| ID | Vaatimus |
| --- | --- |
| TR-01 | Python 3.13 -yhteensopivuus |
| TR-02 | JSON-muotoiset rajapintaviestit |
| TR-03 | REST API |
| TR-04 | SQLite relaatiotietokantana |
| TR-05 | Interaktiivinen API-dokumentaatio |
| TR-06 | Pyyntöjen ja vastausten datamallien dokumentointi |
| TR-07 | Modulaarinen lähdekoodin rakenne |
| TR-08 | HTTP-metodien asianmukainen käyttö |
| TR-09 | Virhetilanteiden hallinta ja virheensietokyky |
| TR-10 | Asennettavat kirjastot requirements.txt-tiedostossa |
| TR-11 | Asennus- ja käyttöohjeet readme.md-tiedostossa |
| TR-12 | Tekninen raportti raportti.md-tiedostossa |
| TR-13 | Tekoälyn käytön dokumentointi raportissa |
| TR-14 | Virtuaaliympäristö ei sisälly palautukseen |

## 7. Projektikohtaiset lisätavoitteet

Seuraavat tavoitteet eivät ole tehtävänannon
pakollisia vaatimuksia, vaan projektissa
noudatettavia kehityskäytäntöjä.

- Git-versionhallinnan käyttäminen
- Yli kaksi Git-committia
- Automaattinen testaus
- Suunnitteluratkaisujen dokumentointi
- Vaatimusten jäljitettävyys
- Selkeä ja helposti ymmärrettävä lähdekoodi

## 8. Suunnittelussa ratkaistavat asiat

Seuraavat asiat määritellään projektin
myöhemmissä suunnitteluvaiheissa.

- Käytettävät Python-kirjastot
- Tietokannan rakenne
- Tietokannan taulut ja relaatiot
- Rajapinnan endpointit
- JSON-viestien rakenteet
- Aikaleimojen käsittely
- Anturien tilojen esitystapa
- HTTP-statuskoodit
- Virheviestien rakenne
- Ohjelman tiedosto- ja kansiorakenne
- Testausmenetelmät

## 9. Hyväksymiskriteerit

- [ ] Kaikki toiminnalliset vaatimukset toteutettu
- [ ] Liiketoimintasäännöt huomioitu
- [ ] Tekniset vaatimukset täytetty
- [ ] Rajapinnan toiminnallisuus testattu
- [ ] Virhetilanteet testattu
- [ ] Interaktiivinen API-dokumentaatio toimii
- [ ] Asennus- ja käyttöohjeet tarkastettu
- [ ] Tekninen raportti valmis
- [ ] Tekoälyn käyttö dokumentoitu
- [ ] Ohjelman käynnistyminen testattu puhtaassa ympäristössä
- [ ] Tekijä ymmärtää ja osaa perustella toteutuksen

## 10. Versionhallinta

| Versio | Päivämäärä | Muutos |
| --- | --- | --- |
| 1.0 | 15.12.2026 | Ensimmäinen vaatimusmäärittely |

## 11. Lähteet

- AnturiAPI – alkuperäinen tehtävänanto,
  anturiAPI-spec.pdf, sivut 1–4.
