class WaterReserve:
    def __init__(self, reserve_id: int, total_capacity: float, water_remaining: float = None):
        self.__reserve_id = reserve_id
        self.__total_capacity = total_capacity
        # par défaut la réserve est pleine
        self.__water_remaining = total_capacity if water_remaining is None else water_remaining

    def getReserveId(self): return self.__reserve_id
    def setReserveId(self, v): self.__reserve_id = v
    def getTotalCapacity(self): return self.__total_capacity
    def setTotalCapacity(self, v): self.__total_capacity = v
    def setWaterRemaining(self, v): self.__water_remaining = v

    def allocateWater(self, amount: float) -> bool:
       
        if self.__water_remaining >= amount:
            self.__water_remaining -= amount
            return True
        return False

    def refill(self, amount: float) -> None:
        # reserve <- min(capacité, reserve + amount)
        self.__water_remaining = min(self.__total_capacity, self.__water_remaining + amount)

    def getWaterRemaining(self) -> float:
        return self.__water_remaining
