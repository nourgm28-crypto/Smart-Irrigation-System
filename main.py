import random
from model import (Farm, SoilMoisture, AirTemperature, Actuator,
                   WaterReserve, History, Controller)

random.seed(1)   # résultats reproductibles (à enlever pour de l'aléatoire réel)

reserves = [WaterReserve(1, total_capacity=100.0)]
actuators = [Actuator(1)]
history = History(1)
controller = Controller(1, moisture_threshold=30, temperature_threshold=32,
                        reserves=reserves, actuators=actuators, history=history)

farm = Farm(1, "Ferme de Batna", "Batna",
            sensors=[SoilMoisture(1, "Parcelle A"), AirTemperature(2, "Parcelle A")],
            actuators=actuators, reserves=reserves, controllers=[controller])

farm.runSimulation(10)
