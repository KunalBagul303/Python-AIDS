#Parallel Processing 

import threading

def Add(A,B):
    Ans = 0
    Ans = A+B
    print("Addition is : ",Ans)

def Sub(A,B):
    Ans = 0
    Ans = A-B
    print("Substraction is : ",Ans)

def main():
    print("main thread started")

    t1 = threading.Thread(target=Add, args=(11,10,))
    t2 = threading.Thread(target=Sub, args=(11,10,)) #ha , tuple create karto data type la karn to koni chnage nahi keru shknar 

    t1.start()
    t2.start()

    print("main thread terminated")


if __name__ == "__main__":
    main()