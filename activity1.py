class myClass:
    __privVar= 27;
    def __privMeth(self):
        print("Im inside class")
    def hello(self):
        print("Priv Value:", myClass.__privVar)
foo = myClass()
foo.hello()
foo.__privMeth()
