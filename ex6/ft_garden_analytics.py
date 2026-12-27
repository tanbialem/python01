class Plant ():
    def __init__(self,
                 name: str,
                 height: float,
                 age: int,
                 ) -> None:
        self._name = name
        if height < 0:
            print("Height can't be negative, default value set (25cm).")
            self._height = 25.0
        else:
            self._height = height
        if age < 0:
            print("Age can't be negative, default value set (10 days).")
            self._age = 10
        else:
            self._age = age
        self.stats_data = self.StatsData()

    def show(self) -> None:
        print(f"{self._name}: {self._height:.1f}cm, {self._age} days old")
        self.stats_data.add_show()

    def grow(self, growness: float = 1) -> None:
        self._height += growness
        self.stats_data.add_grow()

    def age(self, age: int = 1) -> None:
        self._age += age
        self.stats_data.add_age()

    def set_height(self,
                   new_height: float
                   ) -> None:
        if new_height < 0:
            print(f"{self._name}: Error, height can't be negative")
            print("Height update rejected")
        else:
            self._height = new_height
            print(f"Height updated: {new_height}cm")

    def set_age(self,
                new_age: int
                ) -> None:
        if new_age < 0:
            print(f"{self._name}: Error, age can't be negative")
            print("Age update rejected")
        else:
            self._age = new_age
            print(f"Age updated: {new_age}cm")

    def get_height(self) -> float:
        return (self._height)

    def get_age(self) -> int:
        return (self._age)

    def get_name(self) -> str:
        return (self._name)

    @staticmethod
    def check_age(plant_age: int) -> bool:
        if plant_age < 365:
            return False
        else:
            return True

    @classmethod
    def anonymous_plant(cls) -> Plant:
        return cls("Unknown plant", 0.0, 0)

    class StatsData():
        def __init__(self) -> None:
            self._nb_show = 0
            self._nb_age = 0
            self._nb_grow = 0

        def add_show(self) -> None:
            self._nb_show += 1

        def add_age(self) -> None:
            self._nb_age += 1

        def add_grow(self) -> None:
            self._nb_grow += 1

        def get_show(self) -> int:
            return (self._nb_show)

        def get_age(self) -> int:
            return (self._nb_age)

        def get_grow(self) -> int:
            return (self._nb_grow)

        def show_data(self) -> None:
            print(f"Stats: {self.get_grow()} grow, ",
                  f"{self.get_age()} age, {self.get_show()} show")


class Flower(Plant):
    def __init__(self,
                 name: str,
                 height: float,
                 age: int,
                 color: str = "None",
                 bloomed: bool = False) -> None:
        super().__init__(name, height, age)
        self.color = color
        self.bloomed = bloomed

    def show(self) -> None:
        super().show()
        print(f" Color: {self.color}")
        if not self.bloomed:
            print(f" {self._name} has not bloomed yet")
        else:
            print(f" {self._name} is blooming beautifully!")

    def bloom(self) -> None:
        if not self.bloomed:
            self.bloomed = True


class Tree(Plant):
    def __init__(self,
                 name: str,
                 height: float,
                 age: int,
                 trunk_diameter: float = 0.0) -> None:
        super().__init__(name, height, age)
        self.trunk_diameter = trunk_diameter
        self.stats_data: Tree.StatsData = self.StatsData()

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self.trunk_diameter:.1f}cm")

    def produce_shade(self) -> None:
        print("Tree Oak now produces a shade of ",
              f"{self._height:.1f}cm long and ",
              f"{self.trunk_diameter:.1f}cm wide.")
        self.stats_data.add_shade()

    class StatsData(Plant.StatsData):
        def __init__(self) -> None:
            super().__init__()
            self._nb_shade = 0

        def add_shade(self) -> None:
            self._nb_shade += 1

        def get_shade(self) -> int:
            return (self._nb_shade)

        def show_data(self) -> None:
            super().show_data()
            print(f"{self.get_shade()} shade")


class Vegetable(Plant):
    def __init__(self,
                 name: str,
                 height: float,
                 age: int,
                 harvest_season: str = "None",
                 nutritional_value: int = 0) -> None:
        super().__init__(name, height, age)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value

    def show(self) -> None:
        super().show()
        print(f" Harvest season: {self.harvest_season}")
        print(f" Nutritional value: {self.nutritional_value/2}")

    def grow(self, growness: float = 1) -> None:
        super().grow(growness)
        self.nutritional_value += 1

    def age(self, days: int = 1) -> None:
        super().age(days)
        self.nutritional_value += 1


class Seed(Flower):
    def __init__(self,
                 name: str,
                 height: float,
                 age: int,
                 color: str = "None",
                 seeds: int = 0,
                 bloomed: bool = False) -> None:
        super().__init__(name, height, age, color, bloomed)
        if seeds < 0:
            print("The number of seeds cant be negative, ",
                  "value set to default (0)")
            self.seeds = 0
        else:
            self.seeds = seeds

    def show(self) -> None:
        super().show()
        print(f" Seeds: {self.seeds}")

    def bloom(self) -> None:
        super().bloom()
        self.seeds += 42


def show_stats(plant: Plant) -> None:
    plant.stats_data.show_data()


if __name__ == "__main__":
    rose = Flower("Rose", 15.0, 10, "red", False)
    oak = Tree("Oak", 200.0, 365, 5.0)
    sunflower = Seed("Sunflower", 80.0, 45, "yellow", 0, False)
    anonymous = Plant.anonymous_plant()
    print("=== Garden statistics ===")
    print("=== Check year-old")
    print(f"Is 30 days more than a year? -> {Plant.check_age(30)}")
    print(f"Is 400 days more than a year? -> {Plant.check_age(400)}")
    print("\n=== Flower")
    rose.show()
    print("\n[statistics for Rose]")
    rose.stats_data.show_data()
    print("\n[asking the rose to grow and bloom]")
    rose.grow(8.0)
    rose.bloom()
    rose.show()
    print("[statistics for Rose]")
    rose.stats_data.show_data()
    print("\n===Tree")
    oak.show()
    print("[statistics for Oak]")
    oak.stats_data.show_data()
    print("[asking the oak to produce shade]")
    oak.produce_shade()
    print("[statistics for Oak]")
    oak.stats_data.show_data()
    print("\n=== Seed")
    sunflower.show()
    print("[make the sunflower grow, age and bloom]")
    sunflower.age(20)
    sunflower.grow(30)
    sunflower.bloom()
    sunflower.show()
    print("[statistics for Sunflower]")
    sunflower.stats_data.show_data()
    print("\n=== Anonymous")
    anonymous.show()
    print("[statistics for Unknown plant]")
    anonymous.stats_data.show_data()
