"""Simulates soil moisture, temperature, and humidity sensors for a farm field."""
import random
import time


class FieldSensors:
    def __init__(self, field_id="FIELD-01"):
        self.field_id = field_id

    def read(self):
        return {
            "field_id": self.field_id,
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
            "soil_moisture": round(random.uniform(10, 90), 2),   # percent
            "temperature": round(random.uniform(18, 40), 2),      # Celsius
            "humidity": round(random.uniform(20, 90), 2),         # percent
        }
