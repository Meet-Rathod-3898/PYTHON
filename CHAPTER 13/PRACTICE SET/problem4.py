def divisible5(n):
    if(n%5 == 0):
        return True
        return False

a = [123,4643,565,546,45,55,555555,9889,435]
f = list(filter(divisible5,a))
print(f)
