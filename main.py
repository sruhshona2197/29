

# 64. Class Decorator
def decorator(cls):
    cls.version = "1.0"
    return cls

@decorator
class App:
    pass

print(App.version)


# 65. Static Counter
class Visitor:
    count = 0

    def __init__(self):
        Visitor.count += 1

for i in range(3):
    Visitor()

print(Visitor.count)


# 66. Magic Method __repr__
class Student:
    def __init__(self, name):
        self.name = name

    def __repr__(self):
        return f"Student('{self.name}')"

print(Student("Ali"))
