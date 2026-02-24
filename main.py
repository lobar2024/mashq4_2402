class Animal:
    def __init__(self, name):
        self.name = name

    def speak(self):
        print('...')


class Dog(Animal):
    def __init__(self, name, xususiyat):
        super().__init__(name)
        self.xususiyat = xususiyat

    def speak(self):
        super().speak()
        print('vov-vov')


d = Dog('Bobik', '4 oyoqli')
d.speak()
