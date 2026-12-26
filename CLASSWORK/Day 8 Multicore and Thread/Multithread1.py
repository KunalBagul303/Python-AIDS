#serial processing 

def Add(A,B):
    Ans = 0
    Ans = A+B
    print("Addition is : ",Ans)

def Sub(A,B):
    Ans = 0
    Ans = A-B
    print("Substraction is : ",Ans)

def main():
    print("main thread started")

    Add(11,10)
    Sub(11,10)

    print("main thread terminated")


if __name__ == "__main__":
    main()