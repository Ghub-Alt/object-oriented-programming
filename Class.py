Smartphone class with inheritance

class Smartphone:
    def __init__(self, brand, model, storage, color):
        self.brand = brand
        self.model = model
        self.storage = storage
        self.color = color

    def call(self, number):
        print(f"{self.brand} {self.model} is calling {number} 📞")

    def info(self):
        print(
            f"Smartphone: {self.brand} {self.model}, Storage: {self.storage}GB, color {self.color}")


# Inheritance: GamingSmartphone extends Smartphone
class GamingSmartphone(Smartphone):
    def __init__(self, brand, model, storage, color, cooling_system):
        super().__init__(brand, model, storage, color)
        self.cooling_system = cooling_system

    def play_game(self, game):
        print(
            f"{self.brand} {self.model} is playing {game} 🎮 🚀  with {self.cooling_system} cooling system!")


# Example usage
phone1 = Smartphone("Apple", "iPhone 15", 128, "Blue")
phone1.info()
phone1.call("0105272767")

gaming_phone = GamingSmartphone("Lenovo", "Legion Y90", 256, "Silver", "liquid")
gaming_phone.info()
gaming_phone.play_game("PUBG Mobile")
