# Shapez

<a>https://pypi.org/project/shapez/</a>

## Rectangle

### Creating a Rectangle Object
```python
from shapez import shape
myRectangle = shape.Rectangle(length=10, height=50)
```

### Drawing the Rectangle
```python
import turtle
myTurtle = turtle.Turtle()
myRectangle.draw(myTurtle)
```

### Printing the Area
```python
print(myRectangle.area())
```


## Triangle

### Creating a Triangle Object
```python
from shapez import shape
myTriangle = shape.Shape(sides=3, size=50)
```

### Drawing the Triangle
```python
import turtle
myTurtle = turtle.Turtle()
myTriangle.draw(myTurtle)
```

### Printing the Area
```python
print(myTriangle.area())
```

## Circle

### Creating a Circle Object
```python
from shapez import shape
myCircle = shape.Shape(sides=0, size=50)
```

### Drawing the Circle
```python
import turtle
myTurtle = turtle.Turtle()
myTriangle.draw(myTurtle)
```

### Printing the Area
```python
print(myCircle.area())
```

## Tower

### Creating a Tower Object
```python
from shapez import tower
myTower = tower.Tower(myRectangle, layers=3, layer_scale=0.5)
```

### Drawing the Tower
```python
import turtle
myTurtle = turtle.Turtle()
myTower.draw(myTurtle)
```

### Printing the Area
```python
print(myTower.area())
```


