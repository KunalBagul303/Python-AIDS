def CheckPalim():
    Num = int(input("Enter Number :"))
    Temp = Num 
    Rev = 0

    while Num > 0:
        Digit = Num % 10
        Rev = Rev * 10 + Digit
        Num = Num // 10

    if Temp == Rev:
        print("Its a palimdron")
    else:
        print("Its not a palimdron")

CheckPalim()