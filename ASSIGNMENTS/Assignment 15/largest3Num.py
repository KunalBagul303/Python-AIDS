A = int(input("Enter 1st Number : "))
B = int(input("Enter 2nd Number : "))
C = int(input("Enter 3rd Number : "))

result = lambda x,y,z : max(x,y,z)

print("This is the Max Num : ", result(A,B,C))