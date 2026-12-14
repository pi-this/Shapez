# test_square.py
from shapez.shape import Rectangle
import turtle

rectangle_test = Rectangle(length=50, height=50)
turtle_test = turtle.Turtle()

def test_draw_square():
    assert rectangle_test.area == 2500
    print("All tests passed!")

if __name__ == "__main__":
    rectangle_test.draw(turtle_test)
