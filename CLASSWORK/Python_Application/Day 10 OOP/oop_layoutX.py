class Arithematic: 
    def Addition(self,No1,No2):
        return No1 + No2

    def Substraction(self,No1,No2): #self ha this sarkha keyword ahe jo python madhe complasury lehava lagto
        return No1 - No2

def main():
    obj = Arithematic()   
    print(obj.Addition(11,10)) #ata issue nahi 
    print(obj.Substraction(11,10))

if __name__ == "__main__":
    main() 