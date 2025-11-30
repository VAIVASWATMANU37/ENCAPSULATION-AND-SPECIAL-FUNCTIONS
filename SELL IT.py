class AMG_CLK_DTM:
    def __init__(self):
        self.VALUE= "850K"
    def COST(self):
        print("THE CURRENT VALUE OF THE CLK DTM {}".format(self.VALUE))
    def FINALBID(self,FB):
        self.VALUE=FB
C=AMG_CLK_DTM()
C.COST()
C.VALUE="1.2M"
C.COST()