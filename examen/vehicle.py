#act 1
class Vehicle:
    def __init__(self, brand, year):
        self.brand = brand
        self.year = year

    def display_info(self):
        print (f"Brand: {self.brand}, Year: {self.year}")