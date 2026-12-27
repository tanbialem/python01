class Plant ():
    def __init__(self,
                 name: str,
                 height: float,
                 age: int,
                 growness: float = 0.8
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
        self._growness = growness

    def show(self) -> None:
        print(f"{self._name}: {self._height:.1f}cm, {self._age} days old")

    def grow(self) -> None:
        self._height = ((self._height) + (self._growness))

    def age(self) -> None:
        self._age += 1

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


class Flower(Plant):
    def __init__(self,
                 name: str,
                 height: float,
                 age: int,
                 color: str,
                 bloomed: bool = False,
                 growness: float = 0.8) -> None:
        super().__init__(name, height, age, growness)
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
                 trunk_diameter: float,
                 growness: float = 0.8) -> None:
        super().__init__(name, height, age, growness)
        self.trunk_diameter = trunk_diameter

    def show(self) -> None:
        super().show()
        print(f" Trunk diameter: {self.trunk_diameter:.1f}cm")

    def produce_shade(self) -> None:
        print("Tree Oak now produces a shade of ",
              f"{self._height:.1f}cm long and ",
              f"{self.trunk_diameter:.1f}cm wide.")


class Vegetable(Plant):
    def __init__(self,
                 name: str,
                 height: float,
                 age: int,
                 harvest_season: str,
                 nutritional_value: int,
                 growness: float = 0.8) -> None:
        super().__init__(name, height, age, growness)
        self.harvest_season = harvest_season
        self.nutritional_value = nutritional_value

    def show(self) -> None:
        super().show()
        print(f" Harvest season: {self.harvest_season}")
        print(f" Nutritional value: {self.nutritional_value/2}")

    def grow(self) -> None:
        super().grow()
        self.nutritional_value += 1

    def age(self) -> None:
        super().age()
        self.nutritional_value += 1


if __name__ == "__main__":
    p1 = Flower("Rose", 15.0, 10, "Red")
    p2 = Tree("Oak", 200.0, 365, 5.0)
    p3 = Vegetable("Tomato", 50.0, 10, "April", 0)
    print("=== Garden Plant Types ===",
          "\n=== Flower")
    p1.show()
    print("[asking the rose to bloom]")
    p1.bloom()
    p1.show()
    print("\n=== Tree")
    p2.show()
    print("[asking the oak to produce shade]")
    p2.produce_shade()
    print("\n=== Vegetable")
    p3.show()
    print("[asking the tomato to grow and age for 20 days]")
    for i in range(20):
        p3.grow()
        p3.age()
    p3.show()
