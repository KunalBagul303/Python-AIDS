import multiprocessing
import os

def SumEven():
    print("Sumeven  process started with PID : " ,os.getpid())
    print("PID of parent of sumeven is : ",os.getppid())


def SumOdd():    
    print("Sumodd process started with PID : " ,os.getpid())
    print("PID of parent of sumodd is : ",os.getppid())


def main():

    print("Main process  Started with PID : ",os.getpid())
    print("PID of parent process of main process is : ",os.getppid())


    t1 = multiprocessing.process(target=SumEven)
    t2 = multiprocessing.process(target=SumOdd)
    t1.start()
    t2.start()

    t1.join()#join use for the w8ing for the children thread. when childern thread end than main thread run
    t2.join()


    print("Main process Terminated")

if __name__ == "__main__":
    main()