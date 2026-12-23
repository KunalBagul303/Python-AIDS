def Reverse():
    Num = int(input("Enter a Number : "))
    Rev = 0

    while Num > 0:
        Digit = Num % 10
        Rev = Rev * 10 + Digit
        Num = Num // 10

    print("Reverse number : ",Rev)

Reverse()