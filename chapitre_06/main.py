import traceback



def main2():


    for i in range(10):
        if i >50:
            break
        print(i)
    else:
        print("pas break")


class DivBy12Exception(Exception):

    def __init__(self) -> None:
        super().__init__('Division par 12')

def div(a,b):
    if b ==12:
        # raise Exception('Division par 12')
        raise DivBy12Exception()
    return a/b

def call_div(a,b):
    try:
        print("OPEN LOG")
        r = div(a,b)
    except DivBy12Exception as e:
        print("DivBy12Exception traitement intermédiaire")
        raise Exception(" une autre erreur à partir de DivBy12Exception") from e
    finally:
        print("CLOSE LOG")

    return r



def main():
    try:
        a = 2
        b = 12
        c = call_div(a,b)
        print(c)
    except ZeroDivisionError as e:
        print(e)
    # except TypeError as e:
    #     print(e)
    except Exception as e:
        print("Exception",type(e),e)
        traceback.print_exc()
    else:
        print("pas d'erreur")    
    finally:
        print("finally")
        

    print("La suite du code ...")
    

if __name__ == '__main__':
    main()