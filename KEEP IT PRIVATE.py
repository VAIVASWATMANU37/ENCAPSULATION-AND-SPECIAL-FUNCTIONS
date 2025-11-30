class IDK:
    _privateVar= 27
    def _privMeth(self):
        print("I'M INSIDE!!!!!!!")
    def hello(self):
        print("PRIVATE VARIABLE VALUE IS ",IDK._privateVar)
z=IDK()
z.hello()
z._privMeth()