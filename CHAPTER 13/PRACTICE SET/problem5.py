from functools import reduce
m = [123,4643,565,546,45,55,555555,9889,435]

def greater(a,b):
     if(a>b):
       return a
     return b
print(reduce(greater,m))

