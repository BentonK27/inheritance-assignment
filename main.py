class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def greet(self):
        print("Hello, my name is " + self.name)

class Employee(Person):
    def __init__(self, name, age, job):
        super().__init__(name, age)
        self.job = job
    def greet(self):
        print("Hi, I'm " + self.name + " and I'm a " + self.job)

class Engineer(Employee):
    def __init__(self, name, age, specialization):
        super().__init__(name, age, "Engineer")
        self.specialization = specialization
    def build(self):
        print(f"I'm building a {self.specialization}!")

p6 = Engineer("Alex", 28, "bridge")
p7 = Engineer("Jordan", 35, "robot")

p6.greet()
p6.build()
p7.greet()
p7.build()

