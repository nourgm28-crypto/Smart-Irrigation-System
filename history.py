from .reading import Reading


class History:
    """Composition : l'historique possède ses Reading (0..*)."""

    def __init__(self, history_id: int):
        self.__history_id = history_id
        self.__records: list = []        

    def getHistoryId(self): return self.__history_id
    def setHistoryId(self, history_id): self.__history_id = history_id

    def addRecord(self, reading: Reading) -> None:
        self.__records.append(reading)

    def getRecords(self) -> list:
        return list(self.__records)      
