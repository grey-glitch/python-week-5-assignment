# Base Class
class Device:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model

    def device_info(self):
        return f"{self.brand} {self.model}"

# Derived Class (Inheritance from Device)
class Smartphone(Device):
    def __init__(self, brand, model, storage, battery):
        super().__init__(brand, model)  # Inheriting attributes from Device
        self.storage = storage
        self.battery = battery

    def make_call(self, number):
        print(f" Calling {number} from {self.device_info()}...")

    def charge(self):
        print(f" {self.device_info()} is charging...")

    def phone_info(self):
        return f"{self.device_info()} | Storage: {self.storage}GB | Battery: {self.battery}mAh"

# Creating objects
phone1 = Smartphone("Samsung", "Galaxy S24", 256, 5000)
phone2 = Smartphone("Apple", "iPhone 15", 128, 4500)

# Using methods
print(phone1.phone_info())
phone1.make_call("+254712345678")
phone2.charge()
