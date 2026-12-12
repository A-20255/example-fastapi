# Cheatsheet: FastAPI, Databas & Säkerhet

Kursmaterial baserat på [Sanjeev Thiyagarajans FastAPI-kurs](https://github.com).

---

## 1. Grundbegrepp & Arkitektur

* **FastAPI (Ramverk):** Verktyget och kodbiblioteket i Python som används för att bygga själva API:et och styra backend-logiken. Byggt från grunden för att automatiskt följa **OpenAPI-standarden**.
* **Postman (Testverktyg):** Separat program för att skicka HTTP-anrop (`GET`, `POST`, `PUT`, `DELETE`) till ditt API och verifiera svaren.
  * **Postman Environments:** Används för att spara återanvändbara variabler (t.ex. `{{URL}}` och `{{TOKEN}}`).
* **Pydantic:** Externt Python-bibliotek för datavalidering och fältkontroll (t.ex. att `age` måste vara en siffra).
  * *Viktigt:* I äldre kod används `.dict()`, men i moderna Pydantic-versioner används `.model_dump()`.
* **`venv`:** Virtuell miljö för att isolera projektets Python-paket från resten av systemet.
* **`__init__.py`:** Gör att en mapp hanteras som ett Python-paket (*implicit namespace package*).

### Viktiga portar & dokumentation
* **Port `8000`:** Porten där FastAPI-servern och Postman kommunicerar.
* **Port `5432`:** Standardporten för PostgreSQL och pgAdmin.
* **Interaktiv API-dokumentation:**
  * Swagger UI: `http://127.0.0`
  * ReDoc: `http://127.0.0`

### CRUD-operationer & HTTP-metoder

| Operation | HTTP-metod | Endpoint | FastAPI-dekoratör |
| :--- | :--- | :--- | :--- |
| **Create** | `POST` | `/posts` | `@app.post("/posts")` |
| **Read (alla)** | `GET` | `/posts` | `@app.get("/posts")` |
| **Read (en)** | `GET` | `/posts/{id}` | `@app.get("/posts/{id}")` |
| **Update** | `PUT` / `PATCH` | `/posts/{id}` | `@app.put("/posts/{id}")` |
| **Delete** | `DELETE` | `/posts/{id}` | `@app.delete("/posts/{id}")` |

---

## 2. Projektstruktur (Separation of Concerns)

Ett modernt API-projekt delas upp i fyra huvudkategorier för att hålla koden ren och underhållbar:

1. **Konfiguration & Infrastruktur (`database.py`):** Sätter upp kopplingar och grundregler till externa system (t.ex. `engine` och `SessionLocal` mot PostgreSQL).
2. **Modeller & Datastrukturer (`models.py`):** Definierar hur databastabellerna och kolumnerna ser ut i Python (t.ex. `class Post(Base)`). Innehåller ingen affärslogik.
3. **Logik & Endpoints (`main.py` & `routers/`):** Appens hjärna som tar emot anrop, styr flödet, hanterar säkerhet och returnerar svar.
4. **Validering & Scheman (`schemas.py`):** Vakterna som kontrollerar att inkommande och utgående data följer rätt format via Pydantic-modeller.

### Tre principer för databaskopplingar
* **Låna och lämna tillbaka:** Öppna anslutningen, utför databasjobbet och stäng den direkt.
* **Separation of Concerns:** Håll `main.py` ren från databas- och valideringsdetaljer.
* **Dependencies (`Depends`):** Låt FastAPI injicera databassessioner och användarautentisering automatiskt per anrop.

---

## 3. Databas, SQL & ORM

* **Flöde (Traditionell SQL):** `User -> FastAPI -> SQL -> DBMS -> DB`
* **Flöde (Med ORM):** `FastAPI -> Python -> ORM (SQLAlchemy) -> Drivrutin (psycopg) -> SQL -> DB`

### Verktyg & Bibliotek
* **SQLAlchemy (ORM):** Låter dig definiera databastabeller som Python-klasser och skriva databasfrågor helt i Python utan rå SQL. Fristående bibliotek utan direkt koppling till FastAPI.
  * Dokumentation: [SQLAlchemy Session](https://sqlalchemy.org)
* **psycopg / psycopg2:** Databasdrivrutinen (DB-adapter) som sköter kommunikationen mellan Python och PostgreSQL.
  * Dokumentation: [Psycopg Basic Usage](https://psycopg.org)
* **Alembic:** Verktyg för databasmigreringar tillsammans med SQLAlchemy. Låter dig ändra tabeller och kolumner stegvis utan att radera databasen.
  * Dokumentation: [Alembic Documentation](https://sqlalchemy.org)
* **Composite Keys:** En primärnyckel som spänner över två eller flera kolumner tillsammans för att garantera unika rader.

### Skydd mot SQL Injection
Använd **aldrig** Python f-strings för att bygga SQL-frågor. Använd alltid parametriserade frågor (`%s`) så att drivrutinen sanerar indatan:

```python
# GÖR INTE DETTA! (Sårbar för SQL Injection)
cursor.execute(f"INSERT INTO posts (title, content, published) VALUES ('{post.title}', '{post.content}', {post.published})")

# GÖR SÅ HÄR (Säkert sätt med parametrisering)
cursor.execute(
    """INSERT INTO posts (title, content, published) VALUES (%s, %s, %s)""",
    (post.title, post.content, post.published)
)
```

---

## 4. Autentisering & JWT (JSON Web Tokens)

När en användare loggar in samarbetar fem lager: **FastAPI** (tar emot anrop) → **Pydantic** (validerar indata) → **SQLAlchemy** (hämtar användare) → **PostgreSQL** (lagrar data) → **Säkerhet** (verifierar hashat lösenord och skapar JWT).

* **Bibliotek:** Använd `PyJWT` (rekommenderas av FastAPI istället för äldre `python-jose`).
* **Debugger:** Testa och avkoda tokens via [jwt.io](https://jwt.io).
* **Generera en säker hemlig nyckel (Secret Key) i terminalen:**
  ```bash
  python -c "import secrets; print(secrets.token_hex(32))"
  ```

### En JWT-token består av tre delar:
1. **Header:** Anger algoritm och tokentyp (`"alg": "HS256"`, `"typ": "JWT"`).
2. **Payload:** Innehåller datan/claims (t.ex. `user_id` eller `name`). *Obs: Känslig data ska aldrig ligga här eftersom den bara är Base64-kodad.*
3. **Verify Signature:** Skapas genom att signera `base64UrlEncode(header) + "." + base64UrlEncode(payload)` med din hemliga nyckel (`SECRET_KEY`).

![Purpose of Signature](./bilder/signature.png)

---

## 5. Miljövariabler & CORS

### Miljövariabler (`.env`)
Spara aldrig lösenord, databasuppgifter eller `SECRET_KEY` hårdkodade i koden. Lägg dem i en `.env`-fil som är exkluderad i `.gitignore`:

```env
DATABASE_HOSTNAME=localhost
DATABASE_PORT=5432
DATABASE_PASSWORD=ditt_losenord
DATABASE_NAME=fastapi
DATABASE_USERNAME=postgres
SECRET_KEY=din_genererade_64_teckens_nyckel
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60
```

### CORS (Cross-Origin Resource Sharing)
* **Vad det är:** En säkerhetsspärr i webbläsaren. Som standard tillåter API:et bara anrop från webbsidor på *exakt samma domän*. CORS låter dig godkänna anrop från andra domäner (t.ex. din frontend).
* **Vad en Origin är:** Protokoll (`https://`) + Domän (`min-sida.se`) + Port (`:8000`).

```python
from fastapi.middleware.cors import CORSMiddleware

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # Godkända domäner
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
```

---

## 6. Deployment
* **Miljöer:** Ubuntu (VPS/egen server) och Heroku (PaaS).

---
**Heroku** är en molnplattform (PaaS- platform as a service) där man kan lägga upp och köra sin webbapp eller sitt API publikt på nätet utan att behöva sköta en egen server.
* Heroku är inte gratis längre, så använd Render.com
* Render-upplägget
- heroku vet inte hur startar vår program så vi
- startar en fil -> Procfile
- git add --all
- git commit -m "added procfile"
- git push roigin main
- git push herku main
- heroku logs
- git add -all (add.) -> git commit -m "comment" -> git push origin main


---
* In i digitalocean
- Internet (HTTPS) -> ufw -> Nginx -> Gunicorn [ Worker 1 (FastAPI), Worker 2 (FastAPI), ...] -> PostgreSQL

* Namecheap -> domänregistrator
* Certbot -> verktyg som automatisk skaffar och installerar SSL/TLS-certifikat (från Let's Encrypt) på din server så att ditt API kan nås säkert via HTTPS.

---
* lite förklaring att vad händer på render.



