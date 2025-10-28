# book_class.py
# Author: Angeline Wamaitha
# Purpose: Demonstrate simple classes, constructors, and inheritance in Python

# Base class
class Book:
    def __init__(self, title, author, pages):
        self.title = title
        self.author = author
        self.pages = pages

    def describe(self):
        print(f"📖 '{self.title}' is written by {self.author} and has {self.pages} pages.")

# Child class using inheritance
class EBook(Book):
    def __init__(self, title, author, pages, filesize):
        # call the parent class constructor
        super().__init__(title, author, pages)
        self.filesize = filesize

    def describe(self):
        print(f"💻 '{self.title}' by {
