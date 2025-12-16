class dog:
    def __init__(self, name, age,car):
        self.name=name
        self.age=age
        self.car=car

    def __str__(self):
        return f"{self.name} is my dog and he is {self.age} years old and he can drive a car name {self.car}"
    


d=dog("sheru",20,"nano")     
print(d)  