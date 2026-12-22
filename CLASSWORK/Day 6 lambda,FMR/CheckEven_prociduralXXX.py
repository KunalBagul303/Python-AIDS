def CheckEven(No):
    return (No % 2 == 0) #We reduce the function for convert the Def function to lambda function
 
Result = CheckEven(11)

if(Result == True):
    print("It is Even Number")
else:
    print("It is Odd Number")