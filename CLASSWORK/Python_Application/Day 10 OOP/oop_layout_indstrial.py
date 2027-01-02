class Arithematic:
    def __init__(self,A,B):
        self.No1 = A
        self.No2 = B

    def Addition(self):
        return self.No1 + self.No2

    def Substraction(self): 
        return self.No1 - self.No2

def main():
    obj = Arithematic(11,10)   
    print(obj.Addition()) 
    print(obj.Substraction())

if __name__ == "__main__":
    main() 