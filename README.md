
# Weather Sensor Pipeline

## Project Description

The Weather Sensor Pipeline is a Python application that simulates data from local weather sensors.

The application uses object-oriented programming to represent temperature sensors, validates incoming temperature data, processes sensor readings using a generator, and identifies temperatures above 30°C using a list comprehension.

The project consists of three Python files:

- `models.py` - Contains the `Sensor` and `TemperatureSensor` classes.
- `processor.py` - Contains the simulated sensor data, generator function, and high-temperature filtering function.
- `main.py` - Integrates the sensor classes and data-processing functions to run the complete pipeline.

## Setting Up the Virtual Environment

First, navigate to the project directory:

```bash
cd weather_pipeline
python -m venv venv
