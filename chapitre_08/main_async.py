import asyncio
import time

def addsync(a,b):
    return a+b

async def add(a,b):
    await asyncio.sleep(1)
    return a+b

async def main():
    start = time.perf_counter()
    # print('Hello ...')
    # await asyncio.sleep(1)
    # print('... World!')

    # r = await add(2,3)
    # print(r)
    # r1 = await add(22,34)
    # print(r1)

    coroutines = [add(2,3),add(3,6),add(6,8)]

    all_result = await asyncio.gather(*coroutines)
    print(all_result)

    end = time.perf_counter()
    print(f"run_thread {end-start:.3f}s")

if __name__ == '__main__':
    asyncio.run(main())




# def main():
#     print('Hello ...')
#     time.sleep(1)
#     print('... World!')

# if __name__ == '__main__':
#     main()
