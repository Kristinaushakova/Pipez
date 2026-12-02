import datetime


class book:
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


b = book("1984", "Оруэлл", 1949)
print(b)
