class Student:
    def __init__(self,name,phy,math,chem):
        self.name=name
        self.phy=phy
        self.math=math
        self.chem=chem
    def avg(self):
        average=(self.phy+self.math+self.chem)/3
        print("average of the marks:",average)
s1=Student(input("Enter the name of the student:"),
           int(input("enter the marks of the phy:")),
           int(input("enter the marks of the phy:")),
           int(input("enter the marks of the phy:")))
s1.avg()