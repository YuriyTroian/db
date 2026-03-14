# AccuWeather 

**AccuWeather** — це RESTful API для моніторингу погоди, яке дозволяє відстежувати погодинні та денні прогнози, температуру води, а також отримувати сповіщення про погодні катаклізми.
---

##  Особливості
* **Модульна структура**: розділення коду на routes, services, dao та models.
* **Реляційні зв’язки**: використання FOREIGN KEY для зв’язку таблиць (наприклад Cities → Countries).

---

##  Технологічний стек
* **Backend**: Python, Flask.
* **Database**: MySQL.

---

##  Як запустити проєкт

### Бекенд (Flask)
Переконайтеся, що у вас встановлено Python та налаштовано віртуальне середовище.

```powershell
# Перейти у корінь проекту
cd flask_accuweather

# Активувати віртуальне середовище
.\venv\Scripts\activate

# Встановити залежності
pip install -r requirements.txt

# Оновити у `config.py` свої креди DB 

# Запустити сервер
py app.py
```

---
##  API Ендпоінти
* **POST /countries** — Створення країни (приймає name та iso_code).
* **GET /countries/** — Список усіх країн.
* **GET /countries/{id}** — Інформація про країну.
* **PUT /countries/{id}** — Редагування країни.
* **DELETE /countries/{id}** — Видалення країни.
* **GET /cities/by-country/{id}** — Список міст за країною.
* **GET /cities/with_conditions** — Список міст з погодними умовами.

**Такі ж самі ендпоінти існують для `/cities` and `/weather-conditions`.**

---
##  Запуск через Docker
```powershell
# З кореня проекту виконайте:
docker-compose up --build
```
Після запуску сервіси будуть доступні за адресами:

* **Backend API**: <http://localhost:5000>

* **Database (MySQL)**: localhost:3306
---


