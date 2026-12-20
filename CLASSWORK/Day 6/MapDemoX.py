CheckEven = lambda No: (No % 2 == 0) 

Increment = lambda No:  No+1

def main():
    Data = [1,2,3,4,5,6]

    print("Input data : ",Data)

    FData = list(filter(CheckEven,Data))    #Filter means apen je filter lavla ahe tay nusar ale la data manje filter

    print("Data after filter : ",FData)

    MData = list(map(Increment,FData))    #map manje eksath kahi operation karaych asle ter use hoto

    print("Data after map : ",MData)


if __name__ == "__main__":
    main()