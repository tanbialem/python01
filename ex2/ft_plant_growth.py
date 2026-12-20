class Plant ():
    def __init__(self,
                 name: str,
                 height: float,
                 age: int,
                 growness: float
                 ) -> None:
        self.name = name
        self.height = height
        self.age = age
        self.growness = growness

    def show(self) -> None:
        print(f"{self.name}: {self.height}cm, {self.age} days old")

    def grow(self) -> None:
        self.height = ((self.height * 10) + (self.growness * 10))/10
        self.age += 1


def simulate(plant: Plant, days: int) -> None:
    plant_copy = Plant(plant.name,
                       plant.height,
                       plant.age,
                       plant.growness)
    plant.show()
    for i in range(days):
        print(f"=== Day {i + 1} ===")
        plant.grow()
        plant.age()
        plant.show()
    print("Growth this week: ", end="")
    print(f"{((plant.height * 10) - (plant_copy.height * 10))/10}cm")


if __name__ == "__main__":
    simulate(Plant("Rose", 25.0, 30, 0.8), 7)
