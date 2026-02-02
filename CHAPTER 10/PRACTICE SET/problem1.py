class programmer:
    def __init__(self, name, age, lang, salary):
        self.name = name
        self.age = age
        self.lang = lang
        self.salary = salary

p1 = programmer("Alice", 30, "Python", 70000)
print(p1.name, p1.age, p1.lang, p1.salary)

p2 = programmer("Bob", 25, "JavaScript", 60000)
print(p2.name, p2.age, p2.lang, p2.salary)

p3 = programmer("Charlie", 28, "Java", 65000)
print(p3.name, p3.age, p3.lang, p3.salary)