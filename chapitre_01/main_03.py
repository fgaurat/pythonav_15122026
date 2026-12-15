import sys

def main():
    a = 1
    print(hex(id(a)))
    b = 1
    print(hex(id(b)))
    b = 2
    print(hex(id(b)))

    print("getrefcount",sys.getrefcount(3412432314521245322689786))
    e = 3412432314521245322689786
    print("getrefcount",sys.getrefcount(3412432314521245322689786))
    del e
    print("getrefcount",sys.getrefcount(3412432314521245322689786))

    s = "toto"
    # s[0] = "s"

    s1 = "tutu"
    s2 = s+s1
    print(s2)
    i = 12
    s2 = s * i
    print(s2)

    print(50*"#")
    
if __name__ == '__main__':
    main()