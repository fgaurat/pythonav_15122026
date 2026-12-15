

# Closure
def make_incrementor(i):

    def f(j):
        return i+j

    return f



def main():

    do_inc = make_incrementor(10)
    r = do_inc(2)
    print(r) # 12

    r = do_inc(20)
    print(r) # 30

if __name__ == '__main__':
    main()