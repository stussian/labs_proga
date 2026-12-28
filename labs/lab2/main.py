from abc import ABC, abstractmethod


class Pet(ABC):
    @abstractmethod
    def getName(self) -> str:
        pass

    @abstractmethod
    def getAge(self) -> int:
        pass

    @abstractmethod
    def getAgeInHumanYears(self) -> int:
        pass

    @abstractmethod
    def express(self) -> None:
        pass


class Animal(Pet):
    def __init__(self, name: str, age: int):
        self.__name = name
        self.__age = age

    def getName(self) -> str:
        return self.__name

    def getAge(self) -> int:
        return self.__age

    def happyBirthday(self) -> None:
        self.__age += 1


class Parrot(Animal):
    def getAgeInHumanYears(self) -> int:
        return self.getAge() * 5

    def express(self) -> None:
        print(f'{self.getName()}: "Hello!"')
        print(r"""   \
   (o>
\\_//)
 \_/_)
  _|_""")


class Turtle(Animal):
    def getAgeInHumanYears(self) -> int:
        age = self.getAge()
        return 0 if age <= 0 else 15 + (age - 1) * 2

    def express(self) -> None:
        print(r"""  _____     ____
 /      \  |  o |
|        |/ ___\|
|_________/
|_|_| |_|_|""")


class Person:
    def __init__(self, name: str, pet: Pet | None = None):
        self.__name = name
        self.__pet = pet

    def setPet(self, pet: Pet) -> None:
        self.__pet = pet

    def getPetInfo(self) -> None:
        pet = self.__pet
        print("-" * 20)
        if pet is None:
            print(f"{self.__name} has no pet yet")
        else:
            print(f"Pet for {self.__name} is named {pet.getName()}")
            print(f"Age: {pet.getAge()} year(s), about {pet.getAgeInHumanYears()} human years")
            print("And it expresses itself like this:")
            pet.express()
        print("-" * 20)


if __name__ == "__main__":
    jack = Person("Jack", Parrot("Kesha", 3))
    john = Person("John")
    jack.getPetInfo()
    john.getPetInfo()
    john.setPet(Turtle("Zavala", 4))
    john.getPetInfo()
