class Sensor:
    def __init__(self,sensor_id,location):
        self.sensor_id = sensor_id
        self.location = location

class TemperatureSensor(Sensor):
    def record_temperature(self, value):
        self.temperature = value
        try:
            temperature = float(value)

            print(f"Temperature recorded: {temperature}°C")

        except (ValueError, TypeError):
            print("Warning: Invalid temperature value provided.")