class Book:
    def __init__(self, title, author, price):
        self.title = title
        self.author = author
        self.price = price

    def get_info(self):
        return f"Title: {self.title}\nAuthor: {self.author}\nPrice: {self.price}"


book = Book("Python Programming", "John Smith", 250000)

print(book.get_info())