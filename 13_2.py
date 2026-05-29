class Restaurant:

    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type

    def describe_restaurant(self):
        print(f"Название ресторана: {self.restaurant_name}")
        print(f"Тип кухни: {self.cuisine_type}")
        print()

    def open_restaurant(self):
        print(f"Ресторан '{self.restaurant_name}' открыт! Добро пожаловать!\n")

r1 = Restaurant("Союз", "Русская")
r2 = Restaurant("Пхали-Хинкали", "Грузинская")
r3 = Restaurant("Кореана", "Азиатская")

r1.describe_restaurant()
r2.describe_restaurant()
r3.describe_restaurant()