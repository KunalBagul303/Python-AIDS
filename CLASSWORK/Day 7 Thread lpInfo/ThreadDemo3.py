import threading

def Demo():
    print("Inside Demo : ",threading.get_ident())
                                                    #this code have a tow thread Demo and main this why thread num is not same 
def main():
    print("Inside Main : ",threading.get_ident())
    t1 = threading.Thread(target=Demo)
    t1.start()

if __name__ == "__main__":
    main()