# Convention de nommage

# HelloWorld => UpperCamelCase, PascaleCase
# helloWorld => camelCase
# hello_world => snake_case
# hello-world => kebab-case

# UpperCamelCase

class Rectangle:

    # Constructeur
    def __init__(self,longueur=1,largeur=1) -> None:
        self._longueur = longueur
        self._largeur = largeur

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
        return f"{__class__.__name__}:  {self._longueur=}, {self._largeur=}"


    def __eq__(self, value: object) -> bool:
        if not isinstance(value,type(self)):
            return False

        return self._longueur == value._longueur and self._largeur == value._largeur

