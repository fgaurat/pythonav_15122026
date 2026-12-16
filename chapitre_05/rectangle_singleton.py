# Convention de nommage

# HelloWorld => UpperCamelCase, PascaleCase
# helloWorld => camelCase
# hello_world => snake_case
# hello-world => kebab-case

# UpperCamelCase

class Rectangle:

    __slots__ = '_longueur','_largeur'
    _cpt = 0 # static var

    instance = None       # Attribut statique de classe
    def __new__(cls): 
        "méthode de construction standard en Python"
        if cls.instance is None:
            cls.instance = object.__new__(cls)
        return cls.instance


    # Constructeur
    def __init__(self,longueur=1,largeur=1) -> None:
        self._longueur = longueur
        self._largeur = largeur
        Rectangle._cpt+=1


    @classmethod
    def build_from_str(cls,value):
        # l = value.split(";") # ["3","2"]
        
        l = [int(i) for i in value.split(";")] # [3,2]

        # return cls(*[int(i) for i in value.split(";")])
        return cls(*l)

    def __del__(self):
        Rectangle._cpt-=1
        print("def __del__(self)",Rectangle._cpt)

    @staticmethod
    def get_cpt():
        return Rectangle._cpt

    @property
    def longueur(self):
        return self._longueur

    @longueur.setter
    def longueur(self,value):
        if value>0:
            self._longueur = value

    @property
    def largeur(self):
        return self._largeur

    @largeur.setter
    def largeur(self,value):
        self._largeur = value

    @property
    def surface(self):
        return self._longueur * self._largeur

    def __str__(self) -> str:
        return f"{__class__.__name__}:  {self._longueur=}, {self._largeur=}" # <Rectangle at 0x012020>


    def __eq__(self, value: object) -> bool:
        if not isinstance(value,type(self)):
            return False

        return self._longueur == value._longueur and self._largeur == value._largeur

