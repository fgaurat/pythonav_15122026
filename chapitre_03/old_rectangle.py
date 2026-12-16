# Convention de nommage

# HelloWorld => UpperCamelCase, PascaleCase
# helloWorld => camelCase
# hello_world => snake_case
# hello-world => kebab-case

# UpperCamelCase

class Rectangle:

    # Constructeur
    def __init__(self,longueur,largeur) -> None:
        self._longueur = longueur
        self._largeur = largeur

    
    def get_longueur(self): # lecture
        return self._longueur

    def set_longueur(self,value): # ecriture
        if value>0:
            self._longueur = value

    def get_largeur(self):
        return self._largeur

    def set_largeur(self,value):
        self._largeur = value

    def get_surface(self):
        return self._longueur * self._largeur

    largeur = property(get_largeur,set_largeur,doc="Propriété largeur")
    longueur = property(get_longueur,set_longueur,doc="Propriété longueur")