"""
Project: RestoManagerG13
Module: menu.py
Description: Defines MenuItem parent class and its subclasses (HotDish, Drink) 
             demonstrating polymorphism and inheritance for pre-ordering.
Author: Member 3
"""

class MenuItem:
    """Parent class representing any item on the restaurant menu."""
    
    def __init__(self, name: str, price: float):
        """Initializes a menu item with a name and a price."""
        self.__name = name        # Private attribute (Encapsulation)
        self.__price = price      # Private attribute (Encapsulation)

    def get_name(self) -> str:
        """Returns the item name."""
        return self.__name

    def get_price(self) -> float:
        """Returns the item price."""
        return self.__price

    def display_details(self) -> str:
        """Base method to display details (To be overridden by child classes)."""
        return f"{self.__name} - Price: {self.__price:.2f} CFA"


class HotDish(MenuItem):
    """Child class representing a warm meal (Inheritance)."""
    
    def __init__(self, name: str, price: float, cooking_time_minutes: int):
        """Calls parent constructor and adds cooking time attribute."""
        super().__init__(name, price)
        self.__cooking_time = cooking_time_minutes  # Private attribute

    def display_details(self) -> str:
        """Polymorphism: Custom display format for Hot Dishes."""
        return f"[HOT DISH] {self.get_name()} - {self.get_price():.0f} CFA (Prep: {self.__cooking_time} mins)"


class Drink(MenuItem):
    """Child class representing a drink (Inheritance)."""
    
    def __init__(self, name: str, price: float, volume_ml: int):
        """Calls parent constructor and adds volume attribute."""
        super().__init__(name, price)
        self.__volume = volume_ml  # Private attribute

    def display_details(self) -> str:
        """Polymorphism: Custom display format for Drinks."""
        return f"[DRINK] {self.get_name()} - {self.get_price():.0f} CFA ({self.__volume}ml)"


# ==========================================
# TEST SECTION
# ==========================================
if __name__ == "__main__":
    print("Testing Menu Module...")
    dish = HotDish("Grilled Chicken", 5000, 25)
    soda = Drink("Bissap Juice", 500, 330)
    
    print(dish.display_details())
    print(soda.display_details())
