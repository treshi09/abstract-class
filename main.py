#Write a program to create a base class that consists of two functions - one to display a value, and another function is an abstract method. Next, create a subclass that consists of a method similar to the abstract method. Finally, showcase how Abstraction is being implemented in this example.

from abc import ABC, abstractmethod
class bclass(ABC):
    def display(self,value):
        print("The value you passed is ",value)

    @abstractmethod
    def display1(self,value):
        print("The display1 function is ",value)

class subclass(bclass):
    def display1(self,value):
        print("The display1 function is ",value)


obj2=subclass()
obj2.display1(64)
obj2.display("treasure")