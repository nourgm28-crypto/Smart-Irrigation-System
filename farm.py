from datetime import datetime
from .reading import Reading
from .air_temperature import AirTemperature
from .soil_moisture import SoilMoisture


class Farm:
    """Composition : la ferme possède ses capteurs, actionneurs, réserves, contrôleurs."""

    def __init__(self, farm_id: int, farm_name: str, location: str,
                 sensors: list, actuators: list, reserves: list, controllers: list):
        self.__farm_id = farm_id
        self.__farm_name = farm_name
        self.__location = location
        self.__sensors = sensors          # 1..*
        self.__actuators = actuators      # 1..*
        self.__reserves = reserves        # 1..*
        self.__controllers = controllers  # 1..*

    def getFarmId(self): return self.__farm_id
    def setFarmId(self, v): self.__farm_id = v
    def setFarmName(self, v): self.__farm_name = v
    def getLocation(self): return self.__location
    def setLocation(self, v): self.__location = v
    def getSensors(self): return list(self.__sensors)
    def getActuators(self): return list(self.__actuators)
    def getReserves(self): return list(self.__reserves)
    def getControllers(self): return list(self.__controllers)

    def getName(self) -> str:
        return self.__farm_name

    def runSimulation(self, nb_readings: int = 10) -> None:
        # POUR i de 1 à nb_readings :
        #   mesurer chaque capteur (sendData) -> construire un Reading
        #   controller.updateHistory(reading) ; decision <- controller.makeDecision(reading)
        # À la fin : rapport <- controller.generateReport() ; rapport.displayReport()
        controller = self.__controllers[0]
        soil = next(s for s in self.__sensors if isinstance(s, SoilMoisture))
        air = next(s for s in self.__sensors if isinstance(s, AirTemperature))

        print(f"=== Simulation of farm '{self.getName()}' ({self.__location}) ===")
        for i in range(1, nb_readings + 1):
            reading = Reading(i, air.sendData(), soil.sendData(),
                              datetime.now().strftime("%H:%M:%S"))
            controller.updateHistory(reading)
            decision = controller.makeDecision(reading)
            print(f"Reading #{i} [{reading.getTime()}] moisture={reading.getSoilMoisture()} "
                  f"temp={reading.getTemperature()} -> {decision}")

        controller.generateReport().displayReport()
