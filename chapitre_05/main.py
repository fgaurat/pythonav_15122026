from rectangle_singleton import Rectangle
from rectangle import Rectangle as Rectangle2
def main():
    r1 = Rectangle()
    r2 = Rectangle()

    print(hex(id(r1)))
    print(hex(id(r2)))

    a = 2
    print(type(type(a)))

    print(50*'-')
    r3 = Rectangle2()
    r4 = Rectangle2()
    print(hex(id(r3)))
    print(hex(id(r4)))

if __name__ == '__main__':
    main()