def Summation(Values):
    Values = 0
    
    for x in Values:
        Sum = Sum + x
    
    print("Summation is : ", Sum)

def main():
    Data = []

    Size = int(input("Enter number of element : "))

    print("Enter the elements : ")

    for i in range(Size):
        No = int(input())
        Data.append(No)

    Summation(Data)

if __name__ == "__main__":
    main()