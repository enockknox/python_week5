# Base class: Smartphone
class Smartphone:
    def __init__(self, brand, model, storage):
        self.brand = brand            # Public attribute
        self.model = model
        self.__storage = storage      # Private attribute (encapsulation)

    def get_storage(self):
        """Getter for storage"""
        return self.__storage

    def set_storage(self, new_storage):
        """Setter for storage"""
        if new_storage > 0:
            self.__storage = new_storage
        else:
            print("Storage must be positive!")

    def info(self):
        print(f"{self.brand} {self.model} with {self.__storage}GB storage")

# Inherited class: SmartphoneWithCamera
class SmartphoneWithCamera(Smartphone):
    def __init__(self, brand, model, storage, camera_megapixels):
        super().__init__(brand, model, storage)  # Call parent constructor
        self.camera_megapixels = camera_megapixels

    # Overriding info() to include camera details
    def info(self):
        print(f"{self.brand} {self.model} with {self.get_storage()}GB storage and {self.camera_megapixels}MP camera")

# Creating objects
phone1 = Smartphone("TechBrand", "X100", 128)
phone2 = SmartphoneWithCamera("PhotoPhone", "ProMax", 256, 108)

phone1.info()  # Base class info
phone2.info()  # Child class info with camera
