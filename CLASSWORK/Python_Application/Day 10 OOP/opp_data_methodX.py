class Circle:
    PI = 3.14 #classs variable

    def __init__(self,A): #instance method
        self.radius = A  #instance variable

    def Area(self):  #instance method
        return Circle.PI * self.radius * self.radius



print("value of PI is : ",Circle.PI)

cobj = Circle(10.5)
print("Area is : ",cobj.Area())