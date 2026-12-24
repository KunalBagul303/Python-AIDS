A = int(input("Enter 1st Number : "))
B = int(input("Enter 2nd Number : "))

Maximum = lambda x,y : x if x > y else y

print(Maximum(A,B))