class Superhero:
    def __init__(self, name, power):
        self.name = name
        self.power = power
    def display_info(self):
        print(f"Hero Name: {self.name}")
        print(f"Superpower: {self.power}")
class Mutant(Superhero):
    def __init__(self, name, power, unique_ability):
        super().__init__(name, power)
        self.unique_ability = unique_ability
    def display_info(self):
        super().display_info()
        print(f"Unique Ability: {self.unique_ability}")
        print("-" * 20)
hero = Superhero("Superman", "Flight")
mutant = Mutant("Wolverine", "Healing Factor", "Adamantium Claws")
print("Displaying basic hero info:")
hero.display_info()
print("\nDisplaying mutant info:")
mutant.display_info()
