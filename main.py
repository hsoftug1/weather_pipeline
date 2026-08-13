from models import TemperatureSensor
from processor import sensor_data, read_sensor_data, get_high_temperatures

sensor_info = [
    (1, "Kampala"),
    (2, "Entebbe"),
    (3, "Seguku")
]

sensors = {
    sensor_id: TemperatureSensor(sensor_id, location)
    for sensor_id, location in sensor_info
}

for record in read_sensor_data(sensor_data):
    sensor = sensors.get(record["id"])

    if sensor:
        sensor.record_temperature(record["temp"])

print("\nHigh temperatures:")

high_temperatures = get_high_temperatures(sensor_data)

for record in high_temperatures:
    sensor = sensors.get(record["id"])

    print(
        f"Sensor {sensor.sensor_id} | "
        f"Location: {sensor.location} | "
        f"Temperature: {record['temp']}°C"
    )