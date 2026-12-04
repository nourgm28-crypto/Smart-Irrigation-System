import random
from .sensor import Sensor


class SoilMoisture(Sensor):
    def __init__(self, sensor_id: int, location: str,
                 sensor_name: str = "SoilMoisture", unit: str = "%"):
        super().__init__(sensor_id, sensor_name, location, unit)
        self.__soil_moisture = 0

    def getSoilMoisture(self) -> int: return self.__soil_moisture
    def setSoilMoisture(self, soil_moisture: int): self.__soil_moisture = soil_moisture

    def collectData(self) -> int:
        # simulation : -5..105
        self.__soil_moisture = random.randint(-5, 105)
        return self.__soil_moisture
