import sys

x = input("Enter value: ")

print("Data Type:", type(x))
print("Memory Address:", id(x))
print("Size in Bytes:", sys.getsizeof(x))