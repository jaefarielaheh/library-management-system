from book import Book


class Library:

    def __init__(self):
        self.books = {}

    def add_book(self, title, author, book_id):

        if book_id in self.books:
            return False

        book = Book(title, author, book_id)
        self.books[book_id] = book

        return True

    def get_book(self, book_id):
        return self.books.get(book_id)

    def show_all_books(self):

        return list(self.books.values())

    def delete_book(self, book_id):

        book = self.get_book(book_id)

        if book is None:
            return False

        if not book.is_available:
            return False

        del self.books[book_id]

        return True

    def borrow_book(self, book_id):

        book = self.get_book(book_id)

        if book is None or not book.is_available:
            return False

        book.is_available = False

        return True

    def return_book(self, book_id):

        book = self.get_book(book_id)

        if book is None or book.is_available:
            return False

        book.is_available = True

        return True

    def show_available_books(self):

        available_books = []

        for book in self.books.values():

            if book.is_available:
                available_books.append(book)

        return available_books