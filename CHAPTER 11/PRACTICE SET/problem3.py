class emploee():
   salary = 50000
   increment = 15

   @property
   def salaryafterincrement(self):
       return self.salary + (self.salary * self.increment / 100)

   @salaryafterincrement.setter
   def salaryafterincrement(self, salary):
         self.increment = ((salary/self.salary) -1)*100

e = emploee()

e.salaryafterincrement =57500
print(e.increment)