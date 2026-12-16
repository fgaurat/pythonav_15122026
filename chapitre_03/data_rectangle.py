from dataclasses import dataclass
from typing import ClassVar

@dataclass(slots=True)
class DataRectangle:
    cpt:ClassVar[int] = 0
    longueur:int = 1
    largeur:int = 1


    def __post_init__(self):
        DataRectangle.cpt+=1
        
    @property
    def surface(self):
        return self.longueur*self.largeur