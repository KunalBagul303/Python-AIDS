import threading

def main():
    print("Inside Main : ",threading.get_ident())

if __name__ == "__main__":
    main()