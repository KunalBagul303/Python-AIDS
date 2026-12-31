#multithreadiong program convert

import time
import threading

def SumEven(No):
    Sum = 0
    print("Sum Even Thread Strated")
    for i in range(2,No,2):
        Sum = Sum + i

    print("Sum of even elements : ",Sum)

def SumOdd(No):
    Sum = 0
    print("Sum Odd Thread Strated")
    for i in range(1,No,2):
        Sum = Sum + i

    print("Sum of odd elements : ",Sum)

def main():

    print("Main thread Started")

    start_time = time.perf_counter()

    t1 = threading.Thread(target=SumEven, args=(900,))
    t2 = threading.Thread(target=SumOdd, args=(900,))
    t1.start()
    t2.start()

    end_time = time.perf_counter()

    print(f"Time required : {end_time-start_time:.4f}")

    print("Main thread Terminated")

if __name__ == "__main__":
    main()