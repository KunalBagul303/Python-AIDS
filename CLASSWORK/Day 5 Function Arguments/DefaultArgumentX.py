def Area(Radius, PI = 3.14): #Default parameter jeva apen PI che value call nahi keli ter Default Value Call hole
    Result = None
    Result = PI * Radius * Radius
    return Result

def main():
    Ans = Area(10.5) 
    print(Ans)   

    Ans = Area(10.5 , 7.5) # ata apen PI che Value dele ter Default Nahi gheta Ata apen dele li 7.5 call hoele
    print(Ans)

    Ans = Area(PI = 7.5 , Radius=10.5) # Ata Apen KEYWORD use kel ahe.
    print(Ans)

if __name__ == "__main__":
    main()

