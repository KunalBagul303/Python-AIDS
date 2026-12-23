def SumDigits(No):
    No = abs(No)
    Sum = 0

    while No > 0:
        Digit = No % 10 #last digit gheto
        Sum = Sum + Digit #Digite madhe add kerto Sum
        No = No // 10 #last digit kadhto 

    return Sum

Value = int(input("Enter Number :"))
print("Sum of Digitis : ",SumDigits(Value))