CREATE TABLE IF NOT EXISTS weather_history (
    id SERIAL PRIMARY KEY,
    city VARCHAR(100) NOT NULL,
    date DATE NOT NULL,
    max_temperature NUMERIC(5,2),
    min_temperature NUMERIC(5,2),
    precipitation NUMERIC(7,2),
    max_wind_speed NUMERIC(6,2),

    CONSTRAINT unique_city_date UNIQUE (city, date)
);
