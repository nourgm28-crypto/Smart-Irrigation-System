class Reading:
    def __init__(self, reading_num: int, temperature: int, soil_moisture: int, time: str):
        self.__reading_num = reading_num
        self.__temperature = temperature
        self.__soil_moisture = soil_moisture
        self.__time = time

    def getReadingNum(self): return self.__reading_num
    def setReadingNum(self, v): self.__reading_num = v
    def getTemperature(self): return self.__temperature
    def setTemperature(self, v): self.__temperature = v
    def getSoilMoisture(self): return self.__soil_moisture
    def setSoilMoisture(self, v): self.__soil_moisture = v
    def getTime(self): return self.__time
    def setTime(self, v): self.__time = v
