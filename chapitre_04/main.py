
from carre import Carre
from cercle import Cercle
from surface import Surface


def show_surface(forme:Surface):
    print("show_surface",forme.surface)

def main():
    c = Carre(2)
    ce = Cercle(2)
    print("cote",c.cote)
    print("surface",c.surface)
    print(c)
    c.cote = 1000
    print("surface",c.surface)
    print("surface ce",ce.surface)

    show_surface(ce)
    
    show_surface(c)


if __name__ == '__main__':
    main()