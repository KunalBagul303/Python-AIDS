class Demo:
    def __init__(self):
        print("Inside Constructor")

    def __del__(self):
        print("Inside destructor")

def main():
    print("Inside Main")
    obj = Demo()
    del obj #request keli apen destructor la 
    print("End of Main")

if __name__ == "__main__":
    main()