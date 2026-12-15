

# module => nom d'un module = nom du fichier - l'extension .py

def hello(name):
    return f"Bonjour {name}"

if __name__ == "__main__":
    # dunder => double underscore  
    print("debut",__name__) # si executé => __name__ == "__main__" sinon __name__ == "lib"
    r = hello("Fred")
    print(r)
    print("fin lib")