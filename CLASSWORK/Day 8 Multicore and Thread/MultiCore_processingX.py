import time
import multiprocessing
import os

def SumCube(no):
    Sum = 0
    print("PID is : ",os.getpid())
    for i in range(1,no+1):
        Sum = Sum  + (i**3)

    return Sum

def main():
    print("PID of main process is : ",os.getpid())
    start_time = time.perf_counter()

    Data = [10000000,20000000,30000000,40000000]
    Result = []

    pobj = multiprocessing.Pool()

    Result = pobj.map(SumCube,Data)

    pobj.close()
    pobj.join()

    end_time = time.perf_counter()

    print(Result)
    print(f"Time required {end_time-start_time:.4f}")

if __name__ == "__main__":
    main()

