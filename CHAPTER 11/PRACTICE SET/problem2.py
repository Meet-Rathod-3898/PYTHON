class animals:
    pass
class pet(animals):
    pass
class dog(pet):
   @staticmethod
   def bark():
       print("Woof Woof")

d = dog()
d.bark()
