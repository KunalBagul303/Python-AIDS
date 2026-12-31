def CheckEven(no):
    return(no % 2 == 0)

def Incriment(no):
    return no + 1

def Addition(A,B):
    return A + B

def filterX(Task, Elements):
    Result = []

    for no in Elements:
        Ret = Task(no)

        if(Ret == True):
            Result.append(no)

    return Result

def mapX(Task, Elements):
    Result = []

    for no in Elements:
        Ret = Task(no)
        Result.append(Ret)
    return Result

#  [3,5,7,9]
def reduceX(Task, Elements):
    Ret = 0

    for no in Elements:
        Ret = Task(Ret, no)

    return Ret

def main():
    Data = [1,2,3,4,5,6,7,8,9]

    print("Input data : ",Data)

    Fdata = list(filterX(CheckEven, Data)) #filterX(kay kam kraych, kashavar kam kraych )

    print("Data after filter : ", Fdata)  #2,4,6,8

    Mdata = list(mapX(Incriment,Fdata))

    print("Data after map : ", Mdata) #3,5,7,9

    Rdata = reduceX(Addition,Mdata)

    print("Data after reduce : ",Rdata)


if __name__ == "__main__":
    main()