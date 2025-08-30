from abc import ABC,abstractmethod


class animal(ABC):
    @abstractmethod
    def move(self):
        pass


class crabs(animal):
    def move(selfs):
        print ("they dont care about reasherching themselfes")


class plane (animal):
    def move(self):
        print("we made them so we get to describe how the move i say they move")

obj=crabs()
obf=plane()
obj.move()
obf.move()