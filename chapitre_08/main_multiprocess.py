from multiprocessing import Pool
import os
import time

def f(x):
    t=1
    start = time.time()
    while time.time() - start <t:
        pass

    return x*x


def main():
    print(os.cpu_count())
    with Pool() as p:
        print(p.map(f, range(1000)))    


if __name__ == '__main__':
    main()