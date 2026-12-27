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
        print(f"{self.name}: {self.height:.1f}cm, {self.growth_stage} ",
              "days old")

    def grow(self, growness: float = 1) -> None:
        self.height += growness

    def age(self, days: int = 1) -> None:
        self.growth_stage += days


def simulate(plant: Plant, days: int) -> None:
    plant_copy = Plant(plant.name,
                       plant.height,
                       plant.growth_stage)
    plant.show()
    for i in range(days):
        print(f"=== Day {i + 1} ===")
        plant.grow(0.8)
        plant.age(1)
        plant.show()
    print("Growth this week: ", end="")
    print(f"{(plant.height - plant_copy.height):.1f}cm")


if __name__ == "__main__":
    simulate(Plant("Rose", 25.0, 30), 7)
