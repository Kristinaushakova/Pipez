# Тема: объект внутри объекта, списки объектов
# Используй класс Book из задачи 1. Создай класс Library
# хранит список книг
# методы add_book(book)
# remove_book(title)
# find_by_author(author) возвращает список книг автора
# count() возвращает количество книг
# oldest_book() возвращает книгу с самым ранним годом
# Дополнительно: если книг нет oldest_book() должен выбрасывать исключение
import datetime


class Book:
    def __init__(self, title, author, year):
        self.title = title
        self.author = author
        self.year = year
        current_year = datetime.date.today().year
        if year < 0 or year > current_year:
            raise ValueError("Ошибка")

    def info(self):
        return f"{self.title} {self.author} ({self.year})"

    def __str__(self):
        return self.info()

class Library:
    def __init__(self):
        self.books=[]

    def add_book(self, book):
        self.books.append(book)

    def remove_book(self, title):
        for book in self.books:
            if book.title==title:
                self.books.remove(book)

    def find_by_author(self, author):
         found_books=[]
         for book in self.books:
             if book.author==author:
                 found_books.append(book)
         return found_books

    def count(self):
        return len(self.books)

    def oldest_book(self):
        if not self.books:
            raise ValueError("Библиотека пуста")
        oldest=self.books[0]
        for book in self.books:
            if book.year < oldest.year:
                oldest = book
        return oldest

library=Library()
book1 = Book("1984", "Джордж Оруэлл", 1949)
book2 = Book("Скотный двор", "Джордж Оруэлл", 1945)
book3 = Book("Преступление и наказание", "Фёдор Достоевский", 1866)
library.add_book(book1)
library.add_book(book2)
library.add_book(book3)
print("Количество книг:", library.count())

print("Книги Оруэлла:")
for book in library.find_by_author("Джордж Оруэлл"):
    print(book)

print("Самая старая книга:", library.oldest_book())







