from .shape import Rectangle
class Tower:
    def __init__(self, rect, layers, layer_scale=0.8):
        if layer_scale <= 0:
            raise ValueError("layer_scale must be greater than 0")
        self.layers = layers
        self.rect = rect
        self.layer_scale = layer_scale
        self.rects = []
    
    def area(self):
        total = 0
        rect = Rectangle(length=self.rect.length, height=self.rect.height)
        for j in range(self.layers, 0, -1):
            self.rects.append(f"{rect.length}*{rect.height}")
            rect.length *= self.layer_scale
          
        for value in self.rects:
            length, height = value.split("*")
            total += float(length)*float(height)
        return total

    def draw(self, t):
        rect = Rectangle(length=self.rect.length, height=self.rect.height)
        for j in range(self.layers, 0, -1):
            t.penup()
            t.goto(-rect.length/2,j*rect.height) # where do I start the next one?
            t.pendown()
            rect.draw(t)
            rect.length *= self.layer_scale