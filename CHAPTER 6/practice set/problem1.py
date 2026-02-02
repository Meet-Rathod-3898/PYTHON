a = int(input("Enter first number:  "))
b2 = int(input("Enter second number:  "))
c3 = int(input("Enter third number:  "))
d4 = int(input("Enter fourth number:  "))

if (a>=b2) and (a>=c3) and (a>=d4):
    print("First number is the greatest")
elif (b2>=a) and (b2>=c3) and (b2>=d4):
    print("First number is the greatest")

elif (c3>=a) and (c3>=b2) and (c3>=d4):
    print("Third number is the greatest")    
elif (d4>=a) and (d4>=b2) and (d4>=c3):
    print("Fourth number is the greatest")