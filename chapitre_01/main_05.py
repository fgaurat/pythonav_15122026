from collections import deque

def main():
    l = [10,20,30,40,50]
    l.append(60)

    print(l)

    last_value = l.pop()
    print("last_value",last_value)
    print(l)
    l.insert(0,-10)
    print(l)
    first_value = l.pop(0)
    print("first_value",first_value)
    print(l)

    print(50*'-')
    d = deque(l)
    print(d)
    d.appendleft(-10)
    print(d)

    for c in d:
        print(c)






if __name__ == '__main__':
    main()