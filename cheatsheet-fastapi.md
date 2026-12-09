* Alembic -> python-verktyg
* SQLAlchemy -> python-bibiotek

Deplopyment:
* Ubuntu 
* Heroku

---
## FastAPI är ett ramverk (framework):
* verktyget och kodbiblioteket du använder i Python för att bygga  själva API:et och bestämma vad som ska hända på backend.

## Postman är ett testverktyg:
* det är ett separat program (eller webbsida) som du använder för att testa  ditt API.
med postman kan du enkelt skicka alla typer av signaler (som GET, POST, PUT, DELETE) till din Python-kod för att se att din backend svarar rätt.


FastAPI-ramverk är byggt från grunden att automatisk följa OpenAPI-standarden. 

---
pydantic -> extern python-bibliotek som används för datavalidering och fältkontroll. t.ex age är sifra etc.


---
* videon använder han metode .dict() som är från pydantic men det nya är .model_dump()


---
* p 8000 dörren som postman använder.
* p 5432 dörren som python och pgadmin använder.


---
* C reate -> POST -> /posts -> @app.post("/posts")

* R ead -> GET /posts/:id -> @app.get("posts/{id}")
        -> GET /posts -> @app.get("/posts")
* U pdate -> PUT/PATCH -> /posts/:id -> @app.get("/posts/{id}")

* D elete -> DELETE -> /posts/:id -> @app.delete("/posts/{id}")

* [https://github.com/Sanjeev-Thiyagarajan/fastapi-course]

* HTTP status code

* http:127.0.0.1:8000/docs
* http:127.0.0.1:8000/redocs

---
user -> DBMS -> DB

---
 * [basic module usage- psycopg- DB adapter(drivrutin)][https://www.psycopg.org/psycopg3/docs/basic/usage.html]

* [https://docs.sqlalchemy.org/en/21/orm/session.html]



---
SQL-injection
# GÖR INTE DETTA! LIVSFARLIGT!
cursor.execute(f"INSERT INTO posts (title, content, published) VALUES ('{post.title}', '{post.content}', {post.published})")

* det säkra sätet
cursor.execute("""INSERT INTO posts (title, content, published) VALUES (%s, %s, %s)""", 
               (post.title, post.content, post.published)

        
Object Relational Mapper(ORM)

* Traditional
FastAPI <-SQL-> DB
FastAPI <-Python->ORM<-psycopg-SQl->

**ORM**
istead of manually defining tables in postgres, we can define our tables as python models.

queries can be made exclusively through python code. No SQL is necessary.

* SQLALCHEMY -> ORM-verktyg
* SQLALCHEMY standalone library and has no association with FastAPI.

* tre viktigaste pinciperna man ska ta med sig:
- låna och lämna tillbaka (anslutningen)
- separation of concerns (Håll main.py ren)
- dependencies (depends)

* kort sagt: öppna, gör jobbet, stäng direkt.


---
* övergripande delas ett modernt API-projekt upp i fyra huvudkategorier för att uppnå en ren separation of concerns.

1. Konfiguration & infrastruktur (verktygslådan)
- vad det gör: sätter upp kopplingar och grundregler till externa system (som min PostgreSQL-DB). Det gör inget aktivt, utan skapar bara verktygen.
- I mitt projekt: database.py (skapar engine, SessionLocal).

2. Modeller & Datastrukturer (Riktiningarna)
- vad det gör: beskriver hur data ser ut och hur den ska lagras. denna kategori innehåller inga funktioner eller logik, utan är bara rena definitioner av dina tabeller och objekt. 
- I mitt projekt: models.py (skapar class Post(Base) med kolumner.

3. Logik & Endpoints (Dirigenten)
- vad det gör: ter emot anrop från användaren (Postman), styr flödet, kollar säkerhet och bestämmer vad som ska skickas tillbaka. det är appens hjärna.
- I mitt projekt: main.py (innehåller dina @app.get och @app.post).

4. Validering & Scheman (Vakterna)
- vad det gör: kontrollerar att den data anvädnaren skickar in i ditt API är korrekt innan den släpps in i systemet (t.ex. att en e-postadress faktiskt innehålelr ett @).
- I mitt projekt: schemas.py (med Pydantic-modeller, somm förelasaren kommer till lite senare i kursen!). 

* __init__.py -> implicit namespace package
* sessionmake -> global scope

---
* venv -> isolera

---
* JWT Token -> tre delar
- header -> algorithm & token type
        - agl: Hs256,
        - type: JwT
- Payload -> 
        - name: john doe,
- Verify Signature: 
        - HMACSHA256 -> 
                - base64UrlEncode(header) + baser64UrlEncode(payload) + secret(your-256-bit-secret)

![Purpose of Signature](<./bilder/signature.png>)

---
* olika tekniker:
1. FastAPI (för att ta emot anropet och skicka HTTP-felkoder)
2. Pydantic/Schemas (för att validera datan som skickas in)
3. SQLAlchemy/Models (för att prata med databasen)
4. PostgreSQL (själva databasen där användarna ligger)
5. Säkerhet (lösenordshashning och JWT-tokens som kommer härnäst)


---
FastAPI dokumentation är uppdaterad och rekommenderar PyJWT istället för python-jose nuförtiden.

* Detta kommando skapar en egen nyckel i Python:
```bash
python -c "import secrets; print(secrets.token_hex(32))"
``` 
---
https://www.jwt.io/

---
```bash
{
    "email": "abcabccc@gmail.com",
    "password": "password123"
}
```
---
Environment-> postman

---
- nedan avnänds när man vill använda postgres library istället för sqlalchemy
- psycopg2 är Python-bibliotek (databasdrivrutin) som sköter kommumnikation med PostgreSQL

---
- Environment variable (istället hardcoding) that you configure on a computer.

---
- Composite Keys-> spans multiple columns.

---
postgres tutorial -> google

---
users 6 9 10 11 12 13 14 15 16 17 2
posts 31 33 34 37 39 41 43

---
Alembic
https://alembic.sqlalchemy.org/en/latest/

---
- cors policy
- CORS -> Cross Origin Resource Sharing
* CORS allows you to make req from a web browser on one domain to a server on a diff domian.
* by def our API will only allow web browsers running on the same domain as our server to make req to it.

- origin (protokoll: https:// + domian: min-sida.se + port: 8000)



---
- <span style="color:green"> mån 15min </span>
- tis 15min
- ons 60min
- tor 15min
- fre 60min
- lör -min
- sön -60min
* = 8:39 + 3:45-> minst 11:00
* 3.5 timmar per vecka är ett måste



---
source venv/bin/activate
uvicorn main:app --reload
univcorn app.main:app --reload
postman
pgadmin
secret1234 - > bara för postgres
  