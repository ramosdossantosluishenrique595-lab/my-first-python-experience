class Person:
    def __init__(self, name):
        self.name = name

    def talk(self):
        print(f"Hey! my name is {self.name}, how are you doing?")

person = Person("Luís")
person.talk()
person2 = Person("Ana")
person2.talk()