import turtle
class Point:
    """a point"""
    def __init__(self,x,y):
        self.x = x
        self.y = y
    def __str__(self):
        return f"A point at ({self.x}), ({self.y})"
    def draw(self):
        turtle.penup()
        turtle.goto(self.x ,self.y)
        turtle.dot(10)
    def add(self,another_point):
        newx = self.x + another_point.x
        newy = self.y + another_point.y
        turtle.penup()
        turtle.goto(newx,newy)
        turtle.dot(10)
    def multiply(self,another_point):
        newx = self.x * another_point.x
        newy = self.x * another_point.y
        turtle.penup()
        turtle.goto(newx,newy)
        turtle.dot(10)
    


point1 = Point(0,0)
point2 = Point(100,0)
point3 = Point(100,100)
point4 = Point(0,100)
point1.draw()
point2.draw()
point3.draw()
point4.draw()
point2.add(point3)
point2.multiply(point3)

turtle.exitonclick()
