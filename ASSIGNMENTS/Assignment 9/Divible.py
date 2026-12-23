def divisible():
    A = int(input("Enter the Number :"))

    if( A % 3 == 0 and A % 5 == 0):
        print("This Number Divisible by 3 and 5")
    else:
        print("This Number is Not Divisible by 3 and 5")

divisible()