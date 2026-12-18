import time
import threading
import multiprocessing


# CPU bound
def count():
    x = 0
    for _ in range(100_000_000):
        x+=1

def run_seq():
    start = time.perf_counter()
    count()
    count()
    end = time.perf_counter()
    print(f"run_seq {end-start:.2f}s")

def run_thread():
    start = time.perf_counter()
    th1 = threading.Thread(target=count)
    th2 = threading.Thread(target=count)
    th1.start()
    th2.start()
    th1.join()
    th2.join()


    end = time.perf_counter()
    print(f"run_thread {end-start:.2f}s")

def run_process():
    start = time.perf_counter()
    th1 = multiprocessing.Process(target=count)
    th2 = multiprocessing.Process(target=count)
    th1.start()
    th2.start()
    th1.join()
    th2.join()


    end = time.perf_counter()
    print(f"run_process {end-start:.2f}s")

def main():
    run_seq()
    run_thread()
    run_process()
    # Python 3.14.7
    # run_seq 4.01s
    # run_thread 4.02s GIL : Global Interpreter Lock
    # run_process 2.09s
if __name__ == '__main__':
    main()