# import lib as l
# r = l.hello("fred")


from lib import hello as h


def hello(name):
    return f"fonction hello {name}"

def main():
    # r = lib.hello("fred")
    r = hello("fred")
    print(r)
    
    r = h("fred")
    print(r)


if __name__ == '__main__':
    main()