from typing import Protocol


class Surface(Protocol):
    
    @property
    def surface(self)->float:...