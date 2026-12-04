class Library:
    def __init__(self):
        self.books = []

    def add_book(self, book):
        self.books.append(book)
        print("Book added")

    def display(self):
        print("Books:", self.books)

l = Library()

book = input("Enter book name: ")
l.add_book(book)
l.display()
