class Restaurant:
    def __init__(self, restaurant_name, cuisine_type, rating=0):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        self.rating = rating

    def update_rating(self, new_rating):
        self.rating = new_rating

    def describe(self):
        print(f"{self.restaurant_name} - {self.cuisine_type} - Рейтинг: {self.rating}")

r = Restaurant("Союз", "Русская", 3)
r.describe()
r.update_rating(5)
r.describe()