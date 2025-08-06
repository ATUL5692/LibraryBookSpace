from dataclasses import dataclass, asdict
import json

# Book class to hold individual book information
@dataclass
class Book:
    title: str
    author: str
    year: str
    isbn: str
    is_borrowed: bool = False

    @staticmethod
    def from_dict(data):
        return Book(
            title=data['title'],
            author=data['author'],
            year=data['year'],
            isbn=data['isbn'],
            is_borrowed=data['is_borrowed']
        )

# LibraryManager class to handle book operations and file I/O
class LibraryManager:
    def __init__(self, filename='books.txt'):
        self.filename = filename
        self.books = []
        self.load_books()

    def save_books(self):
        with open(self.filename, 'w') as f:
            json.dump([asdict(book) for book in self.books], f, indent=2)

    def load_books(self):
        try:
            with open(self.filename, 'r') as f:
                data = json.load(f)
                self.books = [Book.from_dict(d) for d in data]
        except FileNotFoundError:
            self.books = []

    def add_book(self, book):
        self.books.append(book)
        self.save_books()
        print("Book added successfully!")

    def list_books(self):
        if not self.books:
            print("No books available.")
            return
        print("\n Library Book List:")
        for book in self.books:
            status = "Borrowed" if book.is_borrowed else "Available"
            print(f"{book.title} | {book.author} | {book.year} | {book.isbn} | {status}")

    def search_books(self, keyword):
        found = False
        print(f"\n Search results for '{keyword}':")
        for book in self.books:
            if (keyword.lower() in book.title.lower() or
                keyword.lower() in book.author.lower() or
                keyword.lower() in book.year.lower()):
                status = "Borrowed" if book.is_borrowed else "Available"
                print(f"{book.title} | {book.author} | {book.year} | {book.isbn} | {status}")
                found = True
        if not found:
            print("No matching books found.")

    def borrow_book(self, isbn):
        for book in self.books:
            if book.isbn == isbn:
                if book.is_borrowed:
                    print("Book is already borrowed.")
                else:
                    book.is_borrowed = True
                    self.save_books()
                    print("Book borrowed successfully!")
                return
        print("Book not found.")

    def return_book(self, isbn):
        for book in self.books:
            if book.isbn == isbn:
                if not book.is_borrowed:
                    print("Book is already returned.")
                else:
                    book.is_borrowed = False
                    self.save_books()
                    print(" Book returned successfully!")
                return
        print("Book not found.")

# Helper function to validate ISBN
def is_valid_isbn(isbn):
    return isbn.isdigit() and len(isbn) in (10, 13)

# CLI interface to interact with the user
def main():
    manager = LibraryManager()
    while True:
        print("\n===== Library Menu =====")
        print("1. Add New Book")
        print("2. List All Books")
        print("3. Search Books")
        print("4. Borrow Book")
        print("5. Return Book")
        print("6. Exit")
        choice = input("Enter your choice (1-6): ")

        if choice == '1':
            title = input("Enter book title: ")
            author = input("Enter author: ")
            year = input("Enter publication year: ")
            isbn = input("Enter ISBN: ")
            if not is_valid_isbn(isbn):
                print("Invalid ISBN. Must be 10 or 13 digits.")
                continue
            manager.add_book(Book(title, author, year, isbn))
        elif choice == '2':
            manager.list_books()
        elif choice == '3':
            keyword = input("Enter title, author, or year to search: ")
            manager.search_books(keyword)
        elif choice == '4':
            isbn = input("Enter ISBN to borrow: ")
            if not is_valid_isbn(isbn):
                print("Invalid ISBN. Must be 10 or 13 digits.")
                continue
            manager.borrow_book(isbn)
        elif choice == '5':
            isbn = input("Enter ISBN to return: ")
            if not is_valid_isbn(isbn):
                print("Invalid ISBN. Must be 10 or 13 digits.")
                continue
            manager.return_book(isbn)
        elif choice == '6':
            print("Goodbye! Have a Nice Day")
            break
        else:
            print("Invalid choice. Please select between 1-6.")

# Entry point
if __name__ == '__main__':
    main()
