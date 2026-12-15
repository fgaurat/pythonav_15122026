from functools import wraps

def do_log(log_file):

    def decorator(func):

        @wraps(func)
        def wrapper(*args,**kwargs):
            print('START LOG',log_file,args,kwargs)
            r = func(*args,**kwargs)
            
            print('END LOG',log_file,r)

            # with open(log_file,'w') as f:
            #     print('START LOG',log_file,args,kwargs,file=f)
            #     r = func(*args,**kwargs)
            #     print('END LOG',log_file,r,file=f)
                
            return r
        
        return wrapper

    return decorator

# @do_log
@do_log('lefichier.log')
def say_hello(name):
    """
    Dire bonjour.
    """
    return f"Hello {name}"




def main():
    h = say_hello("Fred")
    print(h)
    # print("doc",say_hello.__doc__)
    # print("name",say_hello.__name__)

if __name__ == '__main__':
    main()