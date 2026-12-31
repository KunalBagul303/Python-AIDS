import threading

def Demo():
    print("Inside Demo : ",threading.get_ident())

def main():                                         #this is signle thread they have a same number of thread
    print("Inside Main : ",threading.get_ident())
    Demo()

if __name__ == "__main__":
    main()