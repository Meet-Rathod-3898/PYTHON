
class inheritance:
    company ="ITC"
    name ="meet"
    salary=50000    

    def show(self):
        print(f"the name is {self.name} and the salary is {self.salary}")
class coder:
    language = "Python"
    def printlanguages(self):
        print(f"out of all languages your language is {self.language}")




class programmer(inheritance, coder):
     company = "ITC INFOTECH"
     def showlanguage(self):
        print(f"the name is {self.name} and he is good in {self.language}")
a = inheritance()
b = programmer()

b.show()
b.showlanguage()
b.printlanguages()