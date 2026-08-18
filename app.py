"""
Smart Agriculture Irrigation System
Simulates field sensors, makes automatic irrigation decisions, logs
everything to SQLite, and serves a live dashboard via Flask.
"""
import threading
import time

from flask import Flask, jsonify, render_template

import database
from sensor_simulator import FieldSensors
from irrigation_controller import IrrigationController

app = Flask(__name__)
database.init_db()

sensors = FieldSensors()
controller = IrrigationController()

latest_reading = {}
latest_pump_status = "OFF"


def background_loop(interval=5):
    global latest_reading, latest_pump_status
    while True:
        reading = sensors.read()
        pump_status = controller.decide(reading)

        latest_reading = reading
        latest_pump_status = pump_status

        database.save_reading(reading, pump_status)
        time.sleep(interval)


@app.route("/")
def dashboard():
    history = database.get_recent(15)
    return render_template(
        "index.html",
        latest=latest_reading,
        pump_status=latest_pump_status,
        history=history,
    )


@app.route("/api/latest")
def api_latest():
    return jsonify({"reading": latest_reading, "pump_status": latest_pump_status})


@app.route("/api/history")
def api_history():
    return jsonify(database.get_recent(30))


if __name__ == "__main__":
    thread = threading.Thread(target=background_loop, daemon=True)
    thread.start()
    app.run(debug=False, port=5000)
