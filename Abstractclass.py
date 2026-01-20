from abc import ABC, abstractmethod 
class Absclass(ABC):
    def print(self,x):
        print("Value passed:", x)
    @abstractmethod
    def task(self):
        print("Inside abstractmethod")
class test_class(Absclass):
    def task(self):
        print("Inside Abstractmethod")
testobj=test_class()
testobj.task()
testobj.print(100)

    