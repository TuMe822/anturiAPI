# AnturiAPI – Tekninen raportti

**Tekijä:** Tuomas Alanko  
**Opintojakso:** Backend-ohjelmointi, SAMK  
**Päivämäärä:** 17.12.2026

## 1. Projektin lähtökohdat ja suunnittelu

Harjoitustyön tavoitteena oli toteuttaa REST-rajapinta kuvitteellisen tehdashallin lämpötila-antureille.

Oma tavoitteeni oli tehdä mahdollisimman yksinkertainen ja toimiva ratkaisu sekä ennen kaikkea ymmärtää, mitä olen tekemässä ja miksi.

Aloitin projektin laatimalla tehtävänannon pohjalta vaatimusmäärittelyn, jonka jälkeen suunnittelin käytettävät teknologiat, tietokannan ja rajapinnan. Näihin suunnitteludokumentteihin palasin säännöllisesti myös ohjelmoinnin aikana.

Suunnitteludokumentit löytyvät projektin docs-hakemistosta.

## 2. Teknologiavalinnat

Ohjelmointikielenä käytin Pythonia ja rajapinnan toteuttamiseen FastAPI:a. FastAPI:n valintaan vaikutti sen suhteellisen yksinkertainen käyttö sekä automaattisesti muodostuva Swagger-dokumentaatio.

Pydanticia käytin tietomallien määrittelyyn ja tietojen validointiin. Uvicorn toimii palvelimena, jolla sovellusta suoritetaan.

Tietokantana käytin tehtävänannon mukaisesti SQLitea. SQL-kyselyt toteutin suoraan Pythonin sqlite3-moduulilla ilman erillistä ORM-kirjastoa, koska halusin ymmärtää myös tietokannan toimintaa.

Kehitysympäristönä toimi oma Debian 13 -Linux-palvelimeni, johon Visual Studio Code oli yhdistetty SSH-yhteydellä. Käytin VS Codessa myös GitHub Copilotia ohjelmoinnin tukena.

## 3. Tietokannan ja rajapinnan suunnittelu

Tietokanta muodostuu neljästä taulusta: blocks, sensors, measurements ja status_history. Taulujen väliset yhteydet toteutin viiteavaimilla.

Lohkot, anturit, mittaukset ja tilahistoria ovat omissa tauluissaan, jotta samoja tietoja ei tarvitse tallentaa tarpeettomasti useaan paikkaan.

Lohko luodaan tarvittaessa anturin lisäämisen tai siirtämisen yhteydessä. Jos anturin siirtämisen jälkeen vanha lohko jää tyhjäksi, se poistetaan.

Rajapinnan resurssien ja endpointien suunnittelua ohjasivat tehtävänannossa kuvatut toiminnot ja tulevien käyttöliittymien tietotarpeet.

Pyrin tekemään endpointien poluista mahdollisimman kuvaavia. Esimerkiksi `/sensors/11/measurements` kertoo suoraan, minkä anturin mittauksia käsitellään.

Tietojen hakemiseen käytin GET-metodia, lisäämiseen POST-metodia, yksittäisten tietojen muuttamiseen PATCH-metodia ja mittausten poistamiseen DELETE-metodia.

Ohjelmakoodin jaoin useampaan tiedostoon toiminnallisuuksien perusteella. Kommentoin koodia suomeksi, jotta minun olisi helpompi ymmärtää sitä myös myöhemmin.

## 4. Testaus ja versionhallinta

Toteutin ja testasin toiminnallisuudet yksi kerrallaan. Testauksessa käytin Swaggeria, curl-komentoja ja SQLite-kyselyitä.

Normaalin toiminnan lisäksi testasin erilaisia virhetilanteita, kuten olemattoman anturin hakemista, virheellisiä lämpötilamittauksia ja saman anturin rekisteröimistä uudelleen.

Mittaushistorian testauksessa tallensin anturille 13 mittausta ja varmistin, että oletushaku palauttaa 10 uusinta mittausta ja aikavälihaku kaikki 13 mittausta.

Git-versionhallinnasta oli konkreettista hyötyä lopputarkastuksessa, kun aikaisemmin toteutetun lohkonvaihtofunktion huomattiin poistuneen vahingossa. Funktion sain palautettua aikaisemmasta commitista.

Lopuksi tarkistin tietokannan eheyden ja endpointien olemassaolon sekä testasin projektin asentamisen ja käynnistämisen kokonaan uudessa virtuaaliympäristössä.

Testaus tehtiin manuaalisesti, eikä projektiin toteutettu erillistä automaattista testausjärjestelmää.

## 5. Tekoälyn hyödyntäminen ja opiskelumenetelmä

Tässä projektissa tekoälyn hyödyntämisen pääpaino oli oman oppimiseni tukemisessa.

Jo ennen varsinaisen ohjelmoinnin aloittamista lähdin laatimaan ChatGPT:n avulla itselleni opiskelua tukevaa kirjaa nimeltä *Road to the AnturiAPI – Full Stack Edition*. Ajatuksena oli saada yksi yhtenäinen opiskelumateriaali, jonka avulla voisin opiskella backend-ohjelmoinnin perusteita ja rakentaa harjoitustyön vaiheittain.

Luin oppaan kannesta kanteen pariin otteeseen ja hyödynsin sitä aktiivisesti koko projektin ajan. Ohjelmoinnin aikana palasin jatkuvasti aihetta käsitteleviin lukuihin sekä aikaisemmin laatimiini suunnitteludokumentteihin.

Mikäli en ymmärtänyt jotakin asiaa tai en saanut itsenäisesti muodostettua ratkaisua, kysyin tekoälyltä vinkkejä etenemiseen, esimerkkejä ja perusteluja. Annoin toisinaan myös omaa ohjelmakoodiani tekoälyn tarkastettavaksi, mikäli en itse löytänyt syntaksi- tai logiikkavirhettä.

Hyödynsin ChatGPT:n lisäksi GitHub Copilotia VS Codessa. Tekoälyltä sain myös konkreettisia koodiehdotuksia ja kokonaisia funktioita, joita hyödynsin vaihtelelevasti projektin toteuttamisessa.

Erityisesti vaatimusmäärittelyn, teknologiavalintojen, tietokannan ja rajapinnan suunnittelussa käytin tekoälyä myös oman ajatteluni haastamiseen ja eri ratkaisuvaihtoehtojen pohtimiseen.

Tekoälyn tuottamien ratkaisujen oikeellisuutta pyrin varmistamaan vertaamalla niitä tehtävänantoon, opiskelumateriaaliin ja suunnitteludokumentteihin. Jokaisen toiminnallisuuden toteuttamisen yhteydessä testasin sen toimintaa käytännössä.

Myös dokumenttikansion sisällön valmistelussa olen käyttänyt tekoälyä tukena.

Olennaista itselleni oli, etten pelkästään saisi harjoitustyötä valmiiksi, vaan ymmärtäisin mahdollisimman hyvin, miten koko järjestelmä toimii.

## 6. Mitä opin?

Projektin aikana ymmärsin huomattavasti paremmin, miten REST-rajapinta, Python ja relaatiotietokanta toimivat yhdessä.

Opin erityisesti HTTP-metodien ja statuskoodien käyttämisestä, Pydanticin tietomalleista, SQL-kyselyistä, tietokantatransaktioista ja virhetilanteiden käsittelystä.

Myös suunnittelun, dokumentoinnin ja versionhallinnan merkitys konkretisoitui projektin aikana.

En koe olevani tämän harjoitustyön jälkeen vielä itsenäinen backend-ohjelmistokehittäjä, mutta ymmärrän nyt huomattavasti paremmin, miten tällainen rajapinta suunnitellaan, toteutetaan ja testataan.

Lopputuloksena syntyi toimiva REST-rajapinta, jossa on 11 varsinaista toiminnallista endpointia sekä sovelluksen juurireitti.

Pyrin tietoisesti välttämään tarpeettoman monimutkaisia ratkaisuja ja suhteuttamaan toteutuksen omaan osaamistasooni sekä tehtävänannon vaatimuksiin.

## 7. Lähteet ja käytetyt työkalut

- SAMK – Backend-ohjelmointi, AnturiAPI-tehtävänanto.
- Road to the AnturiAPI – Full Stack Edition, oma tekoälyavusteisesti laadittu opiskelumateriaali, 2026.
- Python-dokumentaatio: <https://docs.python.org/3.13/>
- FastAPI-dokumentaatio: <https://fastapi.tiangolo.com/>
- Pydantic-dokumentaatio: <https://docs.pydantic.dev/>
- SQLite-dokumentaatio: <https://www.sqlite.org/docs.html>
- OpenAI ChatGPT.
- GitHub Copilot.
