

sensor_data = [{"id": 1, "temp": 22.5},
                {"id": 2, "temp": "error"},
                  {"id": 3, "temp": 31.0}
                  ]

def read_sensor_data(data_list):
    for record in data_list:
        yield record

def get_high_temperatures(data_list):
    return [
         record
         for record in data_list
         if isinstance(record["temp"], (int, float))
         and record["temp"] > 30

    ]