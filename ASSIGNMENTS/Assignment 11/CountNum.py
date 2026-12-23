def CountDigits(No):
    No = abs(No)
    Count = 0

    if No == 0: #this is the condtion 
        return 1  

    while No > 0:
        No = No // 10
        Count = Count + 1

    return Count

Value = int(input("Enter Number : "))
print("Count of Digits :", CountDigits(Value))