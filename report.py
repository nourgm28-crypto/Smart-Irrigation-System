class Report:
    def __init__(self, report_num: int, history=None):
        self.__report_num = report_num
        self.__history = history           
        self.__valid_reading = 0
        self.__invalid_reading = 0
        self.__watering_count = 0
        self.__refusing_count = 0
        self.__total_water_used = 0.0
        self.__water_remaining = 0.0

    def getReportNum(self): return self.__report_num
    def setReportNum(self, v): self.__report_num = v
    def getHistory(self): return self.__history
    def getValidReading(self): return self.__valid_reading
    def setValidReading(self, v): self.__valid_reading = v
    def getInvalidReading(self): return self.__invalid_reading
    def setInvalidReading(self, v): self.__invalid_reading = v
    def getWateringCount(self): return self.__watering_count
    def setWateringCount(self, v): self.__watering_count = v
    def getRefusingCount(self): return self.__refusing_count
    def setRefusingCount(self, v): self.__refusing_count = v
    def getTotalWaterUsed(self): return self.__total_water_used
    def setTotalWaterUsed(self, v): self.__total_water_used = v
    def getWaterRemaining(self): return self.__water_remaining
    def setWaterRemaining(self, v): self.__water_remaining = v

    def displayReport(self) -> None:
        nb = len(self.__history.getRecords()) if self.__history else 0
        print(f"--- REPORT #{self.__report_num} ---")
        print(f"Records in history : {nb}")
        print(f"Valid readings     : {self.__valid_reading}")
        print(f"Invalid readings   : {self.__invalid_reading}")
        print(f"Waterings          : {self.__watering_count}")
        print(f"Refusals           : {self.__refusing_count}")
        print(f"Total water used   : {self.__total_water_used} L")
        print(f"Water remaining    : {self.__water_remaining} L")
