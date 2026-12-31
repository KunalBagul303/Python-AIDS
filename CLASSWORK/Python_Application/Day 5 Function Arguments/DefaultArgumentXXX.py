def Area( Radius=10.5, PI = 3.14 ): #Default

    Result = None
    Result = PI * Radius * Radius
    return Result

def main():
    Ans = Area() 
    print(Ans)   

    Ans = Area(20.5) # radius madhe value jaele positinal ye manune 
    print(Ans)

    Ans = Area(20.5,7.5) # positinal ye manune radius jaele and duseri PI madhe 
    print(Ans)

if __name__ == "__main__":
    main()

