class calculator:
    def __init__(self,n):
        self.n = n
    def square(self):
        return self.n * self.n
    def cube(self):
        return self.n * self.n * self.n
    def squareroot(self):
        return self.n ** 0.5
c1 = calculator(int(input("Enter a number: ")))
print(c1.square(), c1.cube(), c1.squareroot())

