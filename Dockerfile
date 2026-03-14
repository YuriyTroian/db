FROM python:3.11-slim

WORKDIR /accuweather-app

COPY ./requirements.txt /accuweather-app/requirements.txt

RUN pip install --no-cache-dir --upgrade -r requirements.txt

COPY . /accuweather-app

CMD ["python", "app.py"]