from abc import ABC, abstractmethod


class Sensor(ABC):
    """Classe abstraite : abstraction + héritage + polymorphisme."""

    def __init__(self, sensor_id: int, sensor_name: str, location: str, unit: str):
        self._sensor_id = sensor_id        # '#' en UML -> protégé (_)
        self._sensor_name = sensor_name
        self._location = location
        self._unit = unit

    # --- getters / setters ---
    def getSensorId(self): return self._sensor_id
    def setSensorId(self, sensor_id): self._sensor_id = sensor_id
    def getSensorName(self): return self._sensor_name
    def setSensorName(self, sensor_name): self._sensor_name = sensor_name
    def getUnit(self): return self._unit
    def setUnit(self, unit): self._unit = unit
    def getLocation(self) -> str: return self._location
    def setLocation(self, location: str): self._location = location

    # --- opérations ---
    @abstractmethod
    def collectData(self):
        """Mesure une valeur : redéfinie dans chaque sous-classe."""

    def sendData(self):
        # pseudo-code : valeur <- collectData() ; envoyer valeur
        return self.collectData()
