class Plant ():
    def __init__(self,
                 name: str,
                 height: float,
                 growth_stage: int
                 ) -> None:
        self.name = name
        self.height = height
        self.growth_stage = growth_stage

    def show(self) -> None:
        print(f"{self.name}: {self.height:.1f}cm , "
              f"{self.growth_stage} days old")

    def grow(self, growness: float = 1) -> None:
        self.height += growness

    def age(self, days: int = 1) -> None:
        self.growth_stage += days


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
