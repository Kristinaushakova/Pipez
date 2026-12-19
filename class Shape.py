# Тема: базовый класс и наследование
# Создай базовый класс Shape
# метод area() должен выбрасывать NotImplementedError
# метод describe() возвращает строку с названием фигуры и площадью
# Создай классы
# Rectangle(width, height) площадь width * height;
# Circle площадь π * radius².
# Создай список фигур и выведи для каждой describe
# Дополнительно
# метод perimeter
import math


class Shape:
    def area(self):
        raise NotImplementedError

    def describe(self):
        return f"Название фигуры: {self.name}, Площадь: {self.area()}"


class Rectangle(Shape):
    def __init__(self, width, height):
        self.name = "Rectangle"
        self.width = width
        self.height = height
    def perimeter(self):
        return (2*self.width)+(2*self.height)

    def area(self):
        return self.height * self.width


class Circle(Shape):
    def __init__(self, radius):
        self.name = "Circle"
        self.radius = radius
    def perimeter(self):
        return 2*math.pi*self.radius

    def area(self):
        return math.pi * self.radius ** 2


figure = Rectangle(2, 5)
print(figure.describe())
figure2 = Circle(3)
print(figure2.describe())
print("Периметр прямоугольника:", figure.perimeter())
print("Периметр круга:", figure2.perimeter())
