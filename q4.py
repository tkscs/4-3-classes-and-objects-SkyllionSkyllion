import turtle
class Point:
    """a point"""
    def __init__(self,x,y, label = ""):
        self.x = x
        self.y = y
        self.label = label
    def __str__(self):
        return f"{self.label} ({self.x}), ({self.y})"
    def draw(self):
        turtle.penup()
        turtle.goto(self.x ,self.y)
        turtle.dot(10)
        turtle.write(str(self), font = ('Arial',8, 'normal'))
    def add(self,another_point):
        self.x = self.x + another_point.x
        self.y = self.y + another_point.y
        turtle.penup()
        turtle.goto(self.x,self.y)
        turtle.dot(10)
        self.label = self.label + " + add"
        turtle.write(str(self), font = ('Arial',8, 'normal'))
    def multiply(self,another_point):
        self.x = self.x * another_point.x
        self.y = self.y * another_point.y
        turtle.penup()
        turtle.goto(self.x,self.y)
        turtle.dot(10)
        turtle.write(str(self), font = ('Arial',8, 'normal'))
        self.label = self.label + " + multiply"
    def shear(self, constant, constant2):
        self.x = self.x * constant
        self.y = self.y * constant2
        turtle.penup()
        turtle.goto(self.x,self.y)
        turtle.dot(10)
        self.label = self.label + " + shear"
        turtle.write(str(self), font = ('Arial',8, 'normal'))
    def shift(self, constant = 0, constant2 = 0):
        self.x = self.x + constant
        self.y = self.y +constant2
        turtle.penup()
        turtle.goto(self.x,self.y)
        turtle.dot(10)
        self.label = self.label + " + shift"
        turtle.write(str(self), font = ('Arial',8, 'normal'))
    def connect(self, another_point):
        turtle.penup()
        turtle.goto(self.x,self.y)
        turtle.pendown()
        turtle.goto(another_point.x, another_point.y)
        turtle.penup()


    


point1 = Point(0,0, "point1")
point2 = Point(100,0,"point2")
point3 = Point(100,100,"point3")
point4 = Point(0,100,"point4")
point1.draw()
point2.draw()
point3.draw()
point4.draw()
point2.add(point3)
point3.shear(3,2)
point3.shift(-100,-400)
point3.shift(-400,0)    
point1.connect(point3)

turtle.exitonclick()
