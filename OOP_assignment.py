# ----------------------------
# Assignment 1: Smartphone Class
# ----------------------------

class Smartphone:
    def __init__(self, brand, model, storage, battery):
        self.brand = brand
        self.model = model
        self.storage = storage
        self.battery = battery
    
    def call(self, number):
        return f"📞 Calling {number} from {self.model}..."
    
    def charge(self, amount):
        self.battery += amount
        if self.battery > 100:
            self.battery = 100
        return f"🔋 {self.model} charged to {self.battery}%"

# Child Class with Inheritance
class GamingPhone(Smartphone):
    def __init__(self, brand, model, storage, battery, gpu):
        super().__init__(brand, model, storage, battery)  # inherit from Smartphone
        self.gpu = gpu
    
    def play_game(self, game):
        if self.battery > 10:
            self.battery -= 10
            return f"🎮 Playing {game} on {self.model} with {self.gpu} GPU! Battery now {self.battery}%"
        else:
            return f"⚠️ Battery too low to play {game}!"

# ----------------------------
# Activity 2: Polymorphism Challenge
# ----------------------------

class Animal:
    def move(self):
        raise NotImplementedError("Subclass must implement this method!")

class Dog(Animal):
    def move(self):
        return "🐕 Running on 4 legs!"

class Bird(Animal):
    def move(self):
        return "🐦 Flying in the sky!"

class Fish(Animal):
    def move(self):
        return "🐟 Swimming in the water!"

# ----------------------------
# Testing Everything Together
# ----------------------------

if __name__ == "__main__":
    # Test Smartphone & GamingPhone
    phone1 = Smartphone("Samsung", "Galaxy S22", "128GB", 80)
    phone2 = GamingPhone("Asus", "ROG Phone 6", "256GB", 60, "Adreno 730")

    print("--- Smartphone Tests ---")
    print(phone1.call("0712345678"))
    print(phone1.charge(15))
    
    print(phone2.play_game("PUBG"))
    print(phone2.charge(50))

    # Test Polymorphism
    print("\n--- Animal Polymorphism Tests ---")
    animals = [Dog(), Bird(), Fish()]
    for animal in animals:
        print(animal.move())
