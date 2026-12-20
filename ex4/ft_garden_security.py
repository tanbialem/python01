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
        print(f"{self._name}: {self._height}cm, {self._age} days old")

    def grow(self) -> None:
        self._height = ((self._height * 10) + (self._growness * 10))/10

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


if __name__ == "__main__":
    print("=== Garden Security System ===")
    rose = Plant("Rose", 15, 10)
    print(f"Plant created: {rose.get_name()}: "
          f"{rose.get_height()}cm, "
          f"{rose.get_age()} days old\n")

    rose.set_height(25)
    rose.set_age(30)

    print()
    rose.set_height(-5)
    rose.set_age(-3)

    print()
    print(f"Current state: {rose.get_name()}: "
          f"{rose.get_height()}cm, {rose.get_age()} days old")
