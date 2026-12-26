#multithreadiong program convert

import time
import multiprocessing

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

    t1 = multiprocessing.process(target=SumEven, args=(90000,))
    t2 = multiprocessing.process(target=SumOdd, args=(90000,))
    t1.start()
    t2.start()

    t1.join()#join use for the w8ing for the children thread. when childern thread end than main thread run
    t2.join()
    end_time = time.perf_counter()

    print(f"Time required : {end_time-start_time:.4f}")

    print("Main thread Terminated")

if __name__ == "__main__":
    main()