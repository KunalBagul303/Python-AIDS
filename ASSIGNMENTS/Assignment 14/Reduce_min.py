from functools import reduce

number = [2,4,5,6,7,3,4,6,7,8,2]

result = reduce(lambda x, y: x if x < y else y,number)#min(x,y) this method is also use in this 

print(result)