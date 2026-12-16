import math
from calc_geo import CalcGeo

class Cercle(CalcGeo):

    def __init__(self, rayon) -> None:
        self._rayon = rayon
        

    @property
    def rayon(self):
        return self._rayon

    @rayon.setter
    def rayon(self,value):
        self._rayon = value


    def __str__(self) -> str:
        return f"{__class__.__name__}:  {self._rayon=}"

    @property
    def surface(self):
        return math.pi*self._rayon**2