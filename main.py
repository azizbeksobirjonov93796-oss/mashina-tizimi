class Car:
    def __init__(self, car_id, model, color, price):
        self.car_id = car_id
        self.model = model
        self.color = color
        self.price = price

    def show(self):
        print("ID:", self.car_id)
        print("Model:", self.model)
        print("Rang:", self.color)
        print("Narx:", self.price, "som")


cars = []

for i in range(5):
    car_id = int(input("ID: "))
    model = input("Model: ")
    color = input("Rang: ")
    price = int(input("Narx: "))
    cars.append(Car(car_id, model, color, price))

search = int(input("ID kiriting: "))

found = False

for car in cars:
    if car.car_id == search:
        car.show()
        found = True
        break

if not found:
    print("Mashina topilmadi")