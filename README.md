# Smart Agriculture Irrigation System

A purely software IoT project that simulates soil moisture, temperature,
and humidity sensors on a farm field, automatically decides when to turn
an irrigation pump ON or OFF, logs everything, and displays it on a live
dashboard.

## Features
- Simulated multi-sensor field data (soil moisture, temperature, humidity)
- Automated irrigation decision logic based on moisture threshold
- Background data collection thread + Flask dashboard
- Full history logged to SQLite

## Project Structure
```
app.py                     # Flask app + background sensor loop
sensor_simulator.py         # Simulates field sensor readings
irrigation_controller.py    # Decides pump ON/OFF
database.py                  # SQLite storage
templates/index.html
```

## How to Run
```bash
pip install -r requirements.txt
python3 app.py
```
Open http://127.0.0.1:5000 — the dashboard auto-refreshes every 5 seconds
while a background thread keeps generating new readings.

## How It Works
1. A background thread reads simulated sensor data every few seconds.
2. `IrrigationController` checks soil moisture against a threshold (35%).
   Below it, the pump status is set to ON; otherwise OFF.
3. Every reading (plus the pump decision) is saved to SQLite.
4. The dashboard shows the latest values and recent history.

## Possible Extensions
- Add per-zone control for multiple fields
- Add weather-forecast integration to delay irrigation before rain
- Replace simulator with real soil moisture sensors on ESP32
