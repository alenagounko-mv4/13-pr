class Restaurant:

    def __init__(self, restaurant_name, cuisine_type):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type

    def describe_restaurant(self):
        print(f"Название ресторана: {self.restaurant_name}")
        print(f"Тип кухни: {self.cuisine_type}")

    def open_restaurant(self):
        print(f"Ресторан '{self.restaurant_name}' открыт! Добро пожаловать!")

new = Restaurant("Союз", "Русская")

print("Название ресторана:", new.restaurant_name)
print("Тип кухни:", new.cuisine_type)
print()

new.describe_restaurant()
new.open_restaurant()