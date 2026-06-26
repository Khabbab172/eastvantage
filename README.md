# Address Book API

A minimal REST API built with **FastAPI** and **SQLite** that allows users to manage addresses and query nearby locations using the Haversine formula.

---

## Option A: Run Locally

### Prerequisites
- Python 3.12+

### Setup

1. Create a virtual environment
   ```bash
   python -m venv venv
   ```

2. Activate the virtual environment

   **Windows:**
   ```bash
   .\venv\Scripts\activate
   ```
   **Linux/Mac:**
   ```bash
   source venv/bin/activate
   ```

3. Install dependencies
   ```bash
   pip install -r requirements.txt
   ```

4. Run the server (from the `address_book/` directory)
   ```bash
   cd address_book
   uvicorn main:app --reload
   ```

5. Open Swagger UI at: [http://localhost:8000/docs](http://localhost:8000/docs)

---

## Option B: Run with Docker

### Prerequisites
- Docker installed and running

### Build and run

```bash
docker build -t address-book-api .
docker run -p 8000:8000 address-book-api
```

Open Swagger UI at: [http://localhost:8000/docs](http://localhost:8000/docs)

---

## API Endpoints

| Method | Endpoint | Description |
| --- | --- | --- |
| POST | /api/v1/addresses | Create a new address |
| GET | /api/v1/addresses | Get all addresses |
| GET | /api/v1/addresses/nearby | Get addresses within a given distance (km) |
| GET | /api/v1/addresses/{address_id} | Get an address by ID |
| PUT | /api/v1/addresses/{address_id} | Update an address by ID |
| DELETE | /api/v1/addresses/{address_id} | Delete an address by ID |

### Nearby query parameters

| Parameter | Type | Description |
| --- | --- | --- |
| `lat` | float | Latitude of the search origin |
| `long` | float | Longitude of the search origin |
| `distance_km` | float | Search radius in kilometers |