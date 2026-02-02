class inheritance:
    company ="ITC"


    def show(self):
        print("the name is {self.name} and the salary is {self.salary}")

# class programmer:
#      company = "ITC INFOTECH"
#      def show(self):
#         print("the name is {self.name} and the salary is {self.salary}")
#      def showlanguage(self):
#         print("the name is {self.name} and he is good in {self.language}")

class programmer(inheritance):
     company = "ITC INFOTECH"
     def showlanguage(self):
        print("the name is {self.name} and he is good in {self.language}")
a = inheritance()
b = programmer()

print(a.company, b.company)