import random
from .sensor import Sensor


class AirTemperature(Sensor):
    def __init__(self, sensor_id: int, location: str,
                 sensor_name: str = "AirTemperature", unit: str = "°C"):
        super().__init__(sensor_id, sensor_name, location, unit)
        self.__temperature = 0

    def getTemperature(self) -> int: return self.__temperature
    def setTemperature(self, temperature: int): self.__temperature = temperature

    def collectData(self) -> int:
        # simulation : -15..65 (pour obtenir parfois des valeurs invalides)
        self.__temperature = random.randint(-15, 65)
        return self.__temperature
