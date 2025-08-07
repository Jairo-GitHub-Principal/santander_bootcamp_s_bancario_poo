from abc import ABC, abstractmethod
class Transacao(ABC):
    @property
    @abstractmethod
    def valor(self): # pelo fato de ser 
        pass

    @classmethod    
    @abstractmethod
    def registrar(self, conta):
        pass