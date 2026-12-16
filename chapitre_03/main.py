from rectangle import Rectangle
from data_rectangle import DataRectangle
def main():
    
    r = Rectangle(3,2) # Création(appel du constructeur) d'un objet r instance de la class Rectangle
    

    # Interdit ! Accès à membres privés    
    # print("longueur",r._longueur)    # 3
    # r._longueur = -12
    # print("longueur",r._longueur)    # -12
    # r.longueur = -456
    # longueur = r.get_longueur() # lecture de la propriété longueur
    # print(longueur) # 3
    # r.set_longueur(5) # écriture de la propriété longueur
    # print(r.get_longueur()) # 5

    print(r.surface) # 10
    

    r.longueur = 12 # r.set_longueur(12) 
    l = r.longueur # l = r.get_longueur()
    
    print(l)
    print(r.largeur)
    r.largeur = 1000
    print(r.largeur)

    s = str(r)
    print(s)

    r1 = Rectangle(3,2)
    r2 = Rectangle(3,2)
    
    if r1 == r2: # r1.__eq__(r2)
        print("ok")
    else:
        print("ko")


    d1 = DataRectangle(3,4)
    d2 = DataRectangle(3,4)
    if d1 == d2:
        print("ok")
    print(d1)
    print(d2)

    # r3 = Rectangle(3,2)
    # r3.llongueur = 12
    # print(r3.__dict__)
    # print(r3.llongueur)

    print("Nombre de Rectangle",Rectangle.get_cpt())
    line = "3;2"
    r4 = Rectangle.build_from_str(line)
    print(r4)
    


if __name__ == '__main__':
    main()