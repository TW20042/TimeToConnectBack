from abc import ABC, abstractmethod


class databaseAdapter(ABC):

    @abstractmethod
    def doConnect(self):
        pass

    @abstractmethod
    def connect(self):
        pass

    @abstractmethod
    def disconnect(self):
        pass

    @abstractmethod
    def add(self):
        pass

    @abstractmethod
    def drop(self):
        pass

    @abstractmethod
    def getAll(self):
        pass

    @abstractmethod
    def getColumn(self):
        pass

    @abstractmethod
    def getRow(self):
        pass
