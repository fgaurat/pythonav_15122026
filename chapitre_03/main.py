from rectangle import Rectangle

def main():
    r = Rectangle(3,2) # Création(appel du constructeur) d'un objet r instance de la class Rectangle

    # Interdit ! Accès à membres privés    
    # print("longueur",r._longueur)    # 3
    # r._longueur = -12
    # print("longueur",r._longueur)    # -12
    
    
    # longueur = r.get_longueur() # lecture de la propriété longueur
    # print(longueur) # 3

    # r.set_longueur(5) # écriture de la propriété longueur
    # print(r.get_longueur()) # 5



if __name__ == '__main__':
    main()