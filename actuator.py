class Actuator:
    def __init__(self, actuator_id: int, status: str = "OFF"):
        self.__actuator_id = actuator_id
        self.__status = status

    def getActuatorId(self): return self.__actuator_id
    def setActuatorId(self, actuator_id): self.__actuator_id = actuator_id
    def setStatus(self, status): self.__status = status

    def turnOn(self) -> None:
        self.__status = "ON"

    def turnOff(self) -> None:
        self.__status = "OFF"

    def getStatus(self) -> str:
        return self.__status
