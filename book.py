class Book:

    def __init__(self, title, author, book_id):
        self.title = title
        self.author = author
        self.book_id = book_id
        self.is_available = True

    def display_info(self):
        print("Book ID:", self.book_id)
        print("Title:", self.title)
        print("Author:", self.author)

        if self.is_available:
            print("Status: Available")
        else:
            print("Status: Borrowed")

        print("-" * 30)