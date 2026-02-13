class Person:
    def __init__(self, name, height):
        self.name = name
        self.height = height

        if self.height > 2:
            print("Vi gigant!")

person1 = Person("John", 2.1)