

def mult2(l):
    l2 = []
    for i in l:
        l2.append(i*2)
    return l2

def mult2i(i):
    return i*2

def main():
    l = [10,20,30,40,50]
    l2 = mult2(l) 
    print(l2) # [20,40,60,80,100]
    
    # l2 = list(map(mult2i,l))
    
    # Passage en paramètres d'une fonction anonyme, elle n'est pas utilisable ailleurs que dans la fonction map.
    l2 = list(map(lambda i: i*2,l))
    # for i in l2:
    #     print(i)
    print(l2)

    # Compréhension de liste 
    l2 = [i*2 for i in l if i >30]
    print(l2)

    l2 = []
    for i in l:
        if i > 30:
            l2.append(i*2)

if __name__ == '__main__':
    main()