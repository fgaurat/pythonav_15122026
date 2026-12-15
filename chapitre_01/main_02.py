#Scope 

a = 12

def f():
    global a    
    a = 22
    print(a)


def f1():
    # a
    if False:
        a = 22

    print(a)


def main():
    # global a
    # print(a) # 12
    # f() # 22
    # print(a) # 22
    # a=12
    f1()

if __name__ == '__main__':
    main()



