from dataclasses import dataclass

@dataclass
class Dog:
    # Instance variables
    name: str
    breed: str

    # Class variable
    species: str = "Canis familiaris"

    def __post_init__(self):
        # Validation
        if not self.name or not self.breed:
            raise ValueError("Name and breed cannot be empty.")

    def display(self):
        print(f"{'Name':>8} : {self.name}")
        print(f"{'Breed':>8} : {self.breed}")
        print(f"{'Species':>8} : {Dog.species}")

    def __str__(self):
        return f"{self.name} is a {self.breed} ({Dog.species})"


# Create objects for two different breeds
dogs = [
    Dog("Buddy", "Golden Retriever"),
    Dog("Max", "German Shepherd")
]

# Display details using loop (scalable)
for i, dog in enumerate(dogs, start=1):
    print(f"\n🐶 DOG {i}")
    print("-" * 25)
    dog.display()

# Simple summary
print("\n📋 SUMMARY")
print("-" * 25)
for dog in dogs:
    print(dog)