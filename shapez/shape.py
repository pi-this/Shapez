import math
class Rectangle:
    def __init__(self, length, height):
        self.length = length
        self.height = height

    def area(self):
        return self.length*self.height

    def draw(self, t):
        for sides in range(4):
            t.forward(self.length if not sides % 2 else self.height)
            t.left(90)
            
            
class Shape:
    def __init__(self, sides=0, size=100):
        self.sides = sides
        self.size = size
        
    
    def area(self):
        if self.sides == 0:
            radius = self.size / 2
            return math.pi * (radius**2)
        elif self.sides < 3:
            return 0
        else:
            return (self.sides * (self.size**2)) / (4 * math.tan(math.pi / self.sides))

    def draw(self, t):
        if self.sides == 0:
            t.circle(self.size/2)
        else:
            for side in range(self.sides):
                t.forward(self.size)
                t.left(360/self.sides)

 
        
    