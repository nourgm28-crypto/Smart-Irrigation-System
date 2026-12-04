
#  Smart Irrigation System

A Python-based simulation of a smart irrigation system using Object-Oriented Programming (OOP) concepts.

## 📌 Project Overview

This project simulates an intelligent irrigation system that monitors soil moisture and air temperature to determine when a farm needs watering.

The system collects sensor readings, validates the data, calculates water requirements, manages water reserves, and generates reports about irrigation activities.

## ✨ Features

- **Sensor Simulation:** Simulates soil moisture and air temperature measurements.
- **Automatic Irrigation Decisions:** Determines whether watering is necessary based on predefined thresholds.
- **Data Validation:** Detects invalid sensor readings.
- **Water Management:** Tracks available water and allocates it when needed.
- **Actuator Control:** Simulates turning irrigation actuators on and off.
- **History Tracking:** Stores sensor readings.
- **Report Generation:** Summarizes valid readings, invalid readings, watering operations, refusals, and water consumption.

## 🛠️ Technologies Used

- Python
- Object-Oriented Programming (OOP)
- Python Standard Library

## 📂 Project Structure

```text
Smart-Irrigation-System/
│
├── model/
│   ├── __init__.py
│   ├── sensor.py
│   ├── soil_moisture.py
│   ├── air_temperature.py
│   ├── reading.py
│   ├── actuator.py
│   ├── water_reserve.py
│   ├── controller.py
│   ├── farm.py
│   ├── history.py
│   └── report.py
│
├── main.py
│
└── README.md
```

## ⚙️ How to Run

### 1. Clone the repository

```bash
git clone https://github.com/YOUR-USERNAME/Smart-Irrigation-System.git
```

### 2. Navigate to the project directory

```bash
cd Smart-Irrigation-System
```

### 3. Run the simulation

```bash
python main.py
```

No external Python packages are required.

## 🧠 OOP Concepts Applied

This project demonstrates several Object-Oriented Programming concepts:

- **Encapsulation:** Protecting object attributes using private and protected attributes.
- **Inheritance:** Specialized sensor classes inherit from the abstract Sensor class.
- **Abstraction:** The Sensor class defines a common interface for sensor implementations.
- **Polymorphism:** Different sensors implement their own data collection behavior.
- **Composition and Association:** Classes interact to represent the components of an irrigation system.

## 🎓 Academic Context

This project was developed as an individual university mini-project to practice Object-Oriented Programming concepts using Python.

## ⚠️ Limitations

- Sensor readings are randomly generated for simulation purposes.
- Irrigation actuators are simulated in software.
- No physical sensors, pumps, or IoT devices are connected.

## 👨‍💻 Author

Developed as an individual university project.
