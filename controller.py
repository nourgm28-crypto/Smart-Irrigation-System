from .reading import Reading
from .history import History
from .report import Report


class Controller:
    def __init__(self, controller_id: int, moisture_threshold: int, temperature_threshold: int,
                 reserves: list, actuators: list, history: History):
        self.__controller_id = controller_id
        self.__moisture_threshold = moisture_threshold
        self.__temperature_threshold = temperature_threshold
        self.__reserves = reserves        # "requested by" -> 1..* WaterReserve
        self.__actuators = actuators      # "controls"     -> 1..* Actuator
        self.__history = history          # "saves"        -> 1 History
        self.__reports: list = []         # "generates"    -> 0..* Report
        self.__current_report = Report(1, history)   # rapport en cours de remplissage

    # --- getters / setters ---
    def getControllerId(self): return self.__controller_id
    def setControllerId(self, v): self.__controller_id = v
    def getMoistureThreshold(self): return self.__moisture_threshold
    def setMoistureThreshold(self, v): self.__moisture_threshold = v
    def getTemperatureThreshold(self): return self.__temperature_threshold
    def setTemperatureThreshold(self, v): self.__temperature_threshold = v
    def getHistory(self): return self.__history
    def getReports(self): return list(self.__reports)

    # --- opérations ---
    def isValidReading(self, reading: Reading) -> bool:
        m, t = reading.getSoilMoisture(), reading.getTemperature()
        return 0 <= m <= 100 and -10 <= t <= 60

    def calculateWaterNeed(self, reading: Reading) -> int:
        if reading.getSoilMoisture() >= self.__moisture_threshold:
            return 0
        return 10 if reading.getTemperature() < self.__temperature_threshold else 15

    def makeDecision(self, reading: Reading) -> str:
      
        r = self.__current_report
        if not self.isValidReading(reading):
            r.setInvalidReading(r.getInvalidReading() + 1)
            return "INVALID"

        r.setValidReading(r.getValidReading() + 1)
        need = self.calculateWaterNeed(reading)
        if need == 0:
            return "NO WATERING"

        granted = any(res.allocateWater(need) for res in self.__reserves)
        if granted:
            for act in self.__actuators:
                act.turnOn()
                act.turnOff()              # simulation : arrosage instantané
            r.setWateringCount(r.getWateringCount() + 1)
            r.setTotalWaterUsed(r.getTotalWaterUsed() + need)
            return "WATERING"

        r.setRefusingCount(r.getRefusingCount() + 1)
        return "REFUSED"

    def updateHistory(self, reading: Reading) -> None:
        self.__history.addRecord(reading)

    def generateReport(self) -> Report:
        # finalise le rapport en cours, le range, puis en ouvre un nouveau
        report = self.__current_report
        report.setWaterRemaining(sum(res.getWaterRemaining() for res in self.__reserves))
        self.__reports.append(report)
        self.__current_report = Report(report.getReportNum() + 1, self.__history)
        return report
