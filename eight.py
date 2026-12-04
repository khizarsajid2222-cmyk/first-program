#oop ka meaning ha object orieanted programing
#object sa pulha class ati ha 
class bulb:
    design="superior"
    style="good"
bulb1=bulb()
print(bulb1.design, bulb1.style)
#constuction
class student:
    def __init__(self,fullname,marks):
     self.name= fullname
     self.marks=marks
s1= student("uzair",55)
print(s1.name,s1.marks)
#static method
@staticmethod
def hello():
   print('hello')
s1=hello()
f=open('eight.py','r')
f.close()

class car:
    def __init__(self ):
        self.brake=False
        self.cluch=False
        self.exclerator=False
    def start(self):
        self.brake=True
        self.cluch=True
        self.exclerator=True
        print('car started...')
car1=car() 
print(car1.cluch) 