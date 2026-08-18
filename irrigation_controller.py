"""Decides whether the irrigation pump should turn ON or OFF."""

MOISTURE_THRESHOLD = 35.0  # below this, soil is considered too dry


class IrrigationController:
    def decide(self, reading):
        if reading["soil_moisture"] < MOISTURE_THRESHOLD:
            return "ON"
        return "OFF"
