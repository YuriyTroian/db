# flask_accuweather
Flask backend for AccuWeatherDB (MySQL)

## Setup
1. Create MySQL database and run `db/init_db.sql` (the schema + sample data).
2. Update `config.py` with your DB credentials.
3. Install dependencies:
   ```
   pip install -r requirements.txt
   ```
4. Run the app:
   ```
   python app.py
   ```
5. The API is available at `http://localhost:5000/`

## Provided endpoints (examples)
- GET /countries/
- GET /countries/<id>
- POST /countries/
- PUT /countries/<id>
- DELETE /countries/<id>

Similar endpoints exist for `/cities` and `/weather-conditions`.

## Notes
- This project uses simple DAO classes with `mysql-connector-python`. It is intentionally lightweight and easy to read.