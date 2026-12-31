CheckEven = lambda No :  (No % 2 == 0) #this is a lambda function
 
Result = CheckEven(11)

if(Result == True):
    print("It is Even Number")
else:
    print("It is Odd Number")