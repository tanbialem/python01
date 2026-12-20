class Plant ():
    def __init__(self,
                 name: str,
                 height: float,
                 age: int,
                 growness: float = 0.8
                 ) -> None:
        self.name = name
        self.height = height
        self.age = age
        self.growness = growness

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.age} days old")

    def grow(self) -> None:
        self.height = ((self.height * 10) + (self.growness * 10))/10

    def age(self) -> None:
        self.age += 1


if __name__ == "__main__":
    print("=== Plant Factory Output ===")
    rose = Plant("Rose", 25.0, 30)
    oak = Plant("Oak", 200.0, 365)
    cactus = Plant("Cactus", 5.0, 90)
    sunflower = Plant("Sunflower", 90, 45)
    fern = Plant("Fern", 15, 120)
    print("Created: ", end="")
    rose.show()
    print("Created: ", end="")
    oak.show()
    print("Created: ", end="")
    cactus.show()
    print("Created: ", end="")
    sunflower.show()
    print("Created: ", end="")
    fern.show()
