# Assignment 1: Smartphone Class with Inheritance and Encapsulation

class Smartphone:
    def __init__(self, brand, model, price):
        # Private attribute (encapsulation)
        self.__price = price
        self.brand = brand
        self.model = model

    # Method to display phone details
    def display_info(self):
        print(f" Smartphone: {self.brand} {self.model}")
        print(f" Price: ${self.__price}")

    # Setter method to update price safely
    def set_price(self, new_price):
        if new_price > 0:
            self.__price = new_price
            print(f"Price updated to ${self.__price}")
        else:
            print("Invalid price. Must be greater than zero.")

    # Getter method to access private price
    def get_price(self):
        return self.__price


# Child class inheriting from Smartphone
class GamingPhone(Smartphone):
    def __init__(self, brand, model, price, gpu):
        super().__init__(brand, model, price)  # Call parent constructor
        self.gpu = gpu

    def display_info(self):
        # Override parent method (polymorphism)
        super().display_info()
        print(f"GPU: {self.gpu} (Perfect for gaming!)")


# Create objects
phone1 = Smartphone("Samsung", "Galaxy S24", 1200)
phone2 = GamingPhone("Asus", "ROG Phone 8", 1500, "Adreno 750")

# Display info
phone1.display_info()
print("---------------")
phone2.display_info()

# Update and get price
phone1.set_price(1100)
print(f" Updated Price: ${phone1.get_price()}")
