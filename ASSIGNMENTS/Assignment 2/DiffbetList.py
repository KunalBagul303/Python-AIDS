a = 10
b = 10
print(id(a) == id(b))  # True

a = [10]
b = [10]
print(id(a) == id(b))  # False

#- Integers: Small integers are reused in CPython.
# Each list is a separate object with a different ID.