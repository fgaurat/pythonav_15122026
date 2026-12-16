from abc import ABC,abstractmethod,ABCMeta

# class CalcGeo(ABC):
class CalcGeo(metaclass=ABCMeta):

    # @property
    # def surface(self):
    #     raise NotImplementedError('Surface !')

    @property
    @abstractmethod
    def surface(self):
        pass