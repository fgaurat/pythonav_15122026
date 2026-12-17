import time

def count():
    x = 0
    for _ in range(100_000_000):
        x+=1

def run_seq():
    start = time.perf_counter()
    count()
    count()
    end = time.perf_counter()
    print(f"{end-start:.2f}s")

def main():
    run_seq()

if __name__ == '__main__':
    main()