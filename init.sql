-- Schema and sample data (from user)
CREATE DATABASE IF NOT EXISTS AccuWeatherDB;
USE AccuWeatherDB;

-- Countries
CREATE TABLE IF NOT EXISTS Countries (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    iso_code VARCHAR(10) NOT NULL UNIQUE
);

-- Cities
CREATE TABLE IF NOT EXISTS Cities (
    id INT AUTO_INCREMENT PRIMARY KEY,
    country_id INT NOT NULL,
    name VARCHAR(100) NOT NULL,
    is_coastal INT DEFAULT 0,
    FOREIGN KEY (country_id) REFERENCES Countries(id)
);

-- WeatherConditions
CREATE TABLE IF NOT EXISTS WeatherConditions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    code VARCHAR(20) NOT NULL UNIQUE,
    description VARCHAR(150) NOT NULL,
    icon_url VARCHAR(225)
);

-- M:M Cities ⇄ WeatherConditions
CREATE TABLE IF NOT EXISTS CityWeatherCondition (
    city_id INT NOT NULL,
    condition_id INT NOT NULL,
    PRIMARY KEY (city_id, condition_id),
    FOREIGN KEY (city_id) REFERENCES Cities(id),
    FOREIGN KEY (condition_id) REFERENCES WeatherConditions(id)
);

-- HourlyWeather
CREATE TABLE IF NOT EXISTS HourlyWeather (
    id INT AUTO_INCREMENT PRIMARY KEY,
    city_id INT NOT NULL,
    condition_id INT NOT NULL,
    observation_time DATETIME NOT NULL,
    temperature FLOAT,
    humidity_percent INT,
    pressure_hpa INT,
    wind_speed_kmh FLOAT,
    wind_direction VARCHAR(3),
    FOREIGN KEY (city_id) REFERENCES Cities(id),
    FOREIGN KEY (condition_id) REFERENCES WeatherConditions(id)
);

-- DailyWeather
CREATE TABLE IF NOT EXISTS DailyWeather (
    id INT AUTO_INCREMENT PRIMARY KEY,
    city_id INT NOT NULL,
    condition_id INT NOT NULL,
    observation_date DATE NOT NULL,
    temp_min FLOAT,
    temp_max FLOAT,
    precipitation_mm FLOAT,
    avg_humidity_percent INT,
    avg_pressure_hpa INT,
    FOREIGN KEY (city_id) REFERENCES Cities(id),
    FOREIGN KEY (condition_id) REFERENCES WeatherConditions(id)
);

-- WaterTemperature
CREATE TABLE IF NOT EXISTS WaterTemperature (
    id INT AUTO_INCREMENT PRIMARY KEY,
    city_id INT NOT NULL,
    observation_time DATETIME NOT NULL,
    water_temperature FLOAT,
    FOREIGN KEY (city_id) REFERENCES Cities(id)
);

-- Forecast types
CREATE TABLE IF NOT EXISTS ForecastType (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(50) NOT NULL
);

-- Forecast
CREATE TABLE IF NOT EXISTS Forecast (
    id INT AUTO_INCREMENT PRIMARY KEY,
    city_id INT NOT NULL,
    type_id INT NOT NULL,
    forecast_date DATE NOT NULL,
    condition_id INT NOT NULL,
    temp_min FLOAT,
    temp_max FLOAT,
    precipitation_mm FLOAT,
    avg_humidity_percent INT,
    FOREIGN KEY (city_id) REFERENCES Cities(id),
    FOREIGN KEY (type_id) REFERENCES ForecastType(id),
    FOREIGN KEY (condition_id) REFERENCES WeatherConditions(id)
);

-- Alert categories
CREATE TABLE IF NOT EXISTS AlertCategory (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(50) NOT NULL,
    severity_level INT NOT NULL,
    description VARCHAR(150)
);

-- Weather alerts
CREATE TABLE IF NOT EXISTS WeatherAlert (
    id INT AUTO_INCREMENT PRIMARY KEY,
    city_id INT NOT NULL,
    alert_category_id INT NOT NULL,
    issued_at DATETIME NOT NULL,
    expires_at DATETIME NOT NULL,
    message VARCHAR(255) NOT NULL,
    FOREIGN KEY (city_id) REFERENCES Cities(id),
    FOREIGN KEY (alert_category_id) REFERENCES AlertCategory(id)
);

-- Indexes
CREATE INDEX IF NOT EXISTS idx_city_name ON Cities(name);
CREATE INDEX IF NOT EXISTS idx_country_iso ON Countries(iso_code);
CREATE INDEX IF NOT EXISTS idx_weather_code ON WeatherConditions(code);
CREATE INDEX IF NOT EXISTS idx_daily_date ON DailyWeather(observation_date);
CREATE INDEX IF NOT EXISTS idx_hourly_time ON HourlyWeather(observation_time);

-- SAMPLE DATA (truncated - you can paste full sample data if desired)
INSERT IGNORE INTO Countries (name, iso_code) VALUES
('Ukraine', 'UA'), ('USA', 'US'), ('France', 'FR'), ('Japan', 'JP'), ('Australia', 'AU');

INSERT IGNORE INTO Cities (country_id, name, is_coastal) VALUES
(1, 'Kyiv', 0), (1, 'Odessa', 1), (2, 'New York', 1), (2, 'Chicago', 0),
(3, 'Paris', 0), (4, 'Tokyo', 1), (4, 'Osaka', 1),
(5, 'Sydney', 1), (5, 'Melbourne', 0), (5, 'Perth', 1);

INSERT IGNORE INTO WeatherConditions (code, description, icon_url) VALUES
('SUN', 'Sunny', 'sun.png'), ('RAIN', 'Rainy', 'rain.png'),
('CLOUD', 'Cloudy', 'cloud.png'), ('SNOW', 'Snowy', 'snow.png'),
('STORM', 'Stormy', 'storm.png'), ('FOG', 'Foggy', 'fog.png'),
('WIND', 'Windy', 'wind.png');