class Plant ():
    def __init__(self,
                 name: str,
                 height: float,
                 growth_stage: int,
                 growness: float = 0.8
                 ) -> None:
        self.name = name
        self.height = height
        self.growth_stage = growth_stage
        self.growness = growness

    def show(self) -> None:
        print(f"{self.name}: {self.height:.1f}cm , "
              f"{self.growth_stage} days old")

    def grow(self) -> None:
        self.height = ((self.height) + (self.growness))

    def age(self) -> None:
        self.growth_stage += 1


if __name__ == "__main__":
    print("=== Plant Factory Output ===")
    p1 = Plant("Rose", 25.0, 30)
    p2 = Plant("Oak", 200.0, 365)
    p3 = Plant("Cactus", 5.0, 90)
    p4 = Plant("Sunflower", 90, 45)
    p5 = Plant("Fern", 15, 120)
    garden = [p1, p2, p3, p4, p5]
    for plant in garden:
        print("Created: ",)
        plant.show()
