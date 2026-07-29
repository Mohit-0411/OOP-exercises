# Build two classes: Book (a simple object with data) and Library (a container that holds Book objects and can search them).

# Create a Book class
# with attributes:
# title
# and
# author
# .
# Create a Library class
# with an attribute: an empty list called
# books
# .
# Add an add_book method
# to Library that takes a
# Book
# object and adds it to the list.
# Add a list_books method
# that prints all book titles and authors.
# Add a find_by_author method
# that takes an author's name and prints all books by that author.
# Create at least 3 books and 1 library
# , add the books to the library, and test all three methods.

class Book:
    def __init__(self, title, author):
        self.title = title
        self.author = author

class Library:
    def __init__(self):
        self.books = []

    def add_book(self, item):
        self.books.append(item)
        print(f'Added: "{item.title}" by {item.author}')

    def list_books(self):
        print(f"\nLibrary ({len(self.books)} books)")
        for book in self.books:
            print(f'  "{book.title}" --- {book.author}')

    def find_by_author(self, author):
        results = [book for book in self.books if book.author == author]
        if not results:
            print(f"No books by {author}.")
            return
        print(f"\nBooks by {author}-->")
        for book in results:
            print(f'  {book.title}')


b1 = Book("metamorphosis", "Franz Kafka")
b2 = Book("White Nights", "Dostovesky")
b3 = Book("The Hobbit", "J.R.R. Tolkien")

lib = Library()
lib.add_book(b1)
lib.add_book(b2)
lib.add_book(b3)

lib.list_books()
lib.find_by_author("Franz Kafka")