class Shoe:
    def __init__(self, brand, size):
        self.brand = brand
        self.size = size

    @property
    def size(self):
        return self._size

    @size.setter
    def size(self, value):
        if isinstance(value, (int, float)):
            self._size = value
        else:
            raise TypeError("size must be a number")

    def cobble(self):
        print("Your shoe is as good as new!")
        return "Repaired"
