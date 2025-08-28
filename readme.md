# Smartphone Class with Inheritance

This Python script demonstrates object-oriented programming concepts using a basic `Smartphone` class and a derived `GamingSmartphone` class.

# Features

- **Smartphone Class**
  - Stores basic phone details (brand, model, storage, color)
  - Simulates making a call
  - Displays phone info

- **GamingSmartphone Subclass**
  - Inherits from `Smartphone`
  - Adds a `cooling_system` attribute
  - Simulates playing a game

# Example Usage

```python
phone1 = Smartphone("Apple", "iPhone 15", 128, "Blue")
phone1.info()
phone1.call("0105272767")

gaming_phone = GamingSmartphone("Lenovo", "Legion Y90", 256, "Silver", "liquid")
gaming_phone.info()
gaming_phone.play_game("PUBG Mobile")
