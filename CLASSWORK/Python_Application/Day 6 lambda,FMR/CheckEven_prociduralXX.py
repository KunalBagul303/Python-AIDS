def CheckEven(No):
    if(No % 2 == 0):
        return True  #boolean data type used
    else:
        return False

Result = CheckEven(11)

if(Result == True):
    print("It is Even Number")
else:
    print("It is Odd Number")