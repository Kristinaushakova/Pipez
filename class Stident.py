# Класс Student и оценки
# Тема список внутри объекта, методы,__ repr__
# Создай класс Student
# атрибуты: name, grades — список оценок
# метод add_grade(grade) добавляет оценку, если она от 1 до 5, иначе ValueError
# метод average() возвращает средний балл
# метод is_excellent() возвращает True, если средний балл >= 4.5
# __repr__ должен выводить имя и средний балл
# Доп
# сделай так, чтобы список оценок нельзя было заменить снаружи, но можно было получить его копию
class Student:
    def __init__(self, name):
        self.name = name
        self.__grades = []

    def add_grade(self, grade):
        if grade < 1 or grade > 5:
            raise ValueError("Ошибка")
        else:
            self.__grades.append(grade)

    def average(self):
        summa = sum(self.__grades)
        count = len(self.__grades)

        if count == 0:
            raise ValueError("Ошибка")

        average = summa / count
        return average

    def is_excellent(self):
        avg = self.average()
        if avg >= 4.5:
            return True
        else:
            return False

    def __repr__(self):
        return f"Имя: {self.name}, Средний балл: {self.average()}"

    @property
    def grades(self):
        return self.__grades.copy()


student = Student("Маша")

student.add_grade(5)
student.add_grade(4)
student.add_grade(5)

print(student.average())
print(student.is_excellent())
print(student)
print(student.grades)
