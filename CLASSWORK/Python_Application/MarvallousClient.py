from MarvellousTools import*


CheckEven = lambda no :(no % 2 == 0)
Incriment = lambda no : no + 1
Addition =  lambda A,B : A + B


def main():
    Data = [1,2,3,4,5,6,7,8,9]

    print("Input data : ",Data)

    Fdata = list(filterX(CheckEven, Data)) #filterX    (kay kam kraych, kashavar kam kraych )

    print("Data after filter : ", Fdata)  #2,4,6,8

    Mdata = list(mapX(Incriment,Fdata))

    print("Data after map : ", Mdata) #3,5,7,9

    Rdata = reduceX(Addition,Mdata)

    print("Data after reduce : ",Rdata)


if __name__ == "__main__":
    main()