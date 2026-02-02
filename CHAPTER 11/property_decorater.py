class emploee:
    a = 10

    @classmethod
    def show (cls):
        print(f"the class attribute  of a is {cls.a}")

    @property
    def name(self):
        return self._name
    @name.setter
    def name(self, value):
        self._name = value



e = emploee()
e.name = "meet"
print(e.name)
e.a = 46
e.show()
