
def hello(**kwargs):
    print(kwargs)
    print("name",kwargs['name'],"firstname",kwargs['firstname'])


# def hello(name,firstname):
#     print("name",name,"firstname",firstname)



def add(*a):
    """
    Calcule la somme de tous les éléments de la liste d'entrée.

    """

    print(a)
    r = 0
    for i in a:
        r+=i
    # return sum(a)
    return r


# def f(a,b)
def f(a,b,/): # pos only
# def f(*,a,b): # kw only
    print(a,b)


def main():
    l = [10,20,30,40,50]
    # r = add(l)
    r = add(10,20,30,40,50)
    print(r) # 150
    r = add(*l) # add([10,20,30,40,50]) => add(10,20,30,40,50)
    # print(r) # 150
    print(50*"-")

    a,b,c,*d,e = 0,1,2,3,4,5,6
    
    print(a)
    print(b)
    print(c)
    print(d)
    print(e)
    
    hello(firstname='fred',name='Gaurat')

    d = {'firstname':'fred','name':'Gaurat'}
    hello(**d) # hello(firstname='fred',name='Gaurat')

    f(1,2)
    f(a=1,b=2)


if __name__ == '__main__':
    main()