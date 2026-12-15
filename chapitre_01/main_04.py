import copy

def main():
    l = [10,20,30,40,50]
    print(len(l))
    print(l[len(l)-1])
    print(l[-1])
    print(l[1:4]) # l[1:4[
    print(l[2:]) # Par défaut jusqu'à la fin.
    print(l[:3]) # Par défaut à partir du début.
    print(l[:]) 
    
    # l1 = l.copy()
    # l1 = copy.copy(l)
    l1 = l[:]
    l[0] = 1000
    print(l)    # [1000,20,30,40,50]
    print(l1)   # [10,20,30,40,50]


    l = [
        [10,20,30],
        [40,50,60],
        [70,80,90],
    ]
    l1 = copy.deepcopy(l)
    l[1][1] = 5000
    print(l)
    print(l1)
if __name__ == '__main__':
    main()