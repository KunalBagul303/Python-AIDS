M = int(input("Enter Marks : "))

if(M >= 75):
    print("Distinction")
elif(M<=75 and M>=60):
    print("First class")
elif(M<=60 and M>=50):
    print("Secound class")
else:
    print("Fail")