class P:
    def __init__(self,X=0,Y=0):
        self.X=X
        self.Y=Y
    def __str__(self):
        return("{0},{1}".format(self.X,self.Y))
PX=P(2,3)
print(PX)