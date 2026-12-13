from library import Library

library = Library()


while True:

    print("\n===== LIBRARY MANAGEMENT SYSTEM =====")

    print("1. Add Book")
    print("2. Show All Books")
    print("3. Search Book")
    print("4. Delete Book")
    print("5. Borrow Book")
    print("6. Return Book")
    print("7. Show Available Books")
    print("8. Exit")

    choice = input("Choose an option: ")

    # Add Book
    if choice == "1":

        title = input("Enter book title: ").strip()
        author = input("Enter author name: ").strip()
        book_id = input("Enter book ID: ").strip()

        if not title or not author or not book_id:
            print("All fields are required!")

        elif library.add_book(title, author, book_id):
            print("Book added successfully!")

        else:
            print("Book ID already exists!")

    # Show All Books
    elif choice == "2":

        books = library.show_all_books()

        if not books:
            print("No books found!")

        else:
            for book in books:
                book.display_info()

    # Search Book
    elif choice == "3":

        book_id = input("Enter book ID: ").strip()
        book = library.get_book(book_id)

        if book:
            book.display_info()

        else:
            print("Book not found!")

    # Delete Book
    elif choice == "4":

        book_id = input("Enter book ID: ").strip()

        if library.delete_book(book_id):
            print("Book deleted successfully!")

        else:
            print("Book not found or currently borrowed!")

    # Borrow Book
    elif choice == "5":

        book_id = input("Enter book ID: ").strip()

        if library.borrow_book(book_id):
            print("Book borrowed successfully!")

        else:
            print("Book not available!")

    # Return Book
    elif choice == "6":

        book_id = input("Enter book ID: ").strip()

        if library.return_book(book_id):
            print("Book returned successfully!")

        else:
            print("Book not found or was not borrowed!")

    # Show Available Books
    elif choice == "7":

        books = library.show_available_books()

        if not books:
            print("No available books!")

        else:
            for book in books:
                book.display_info()

    # Exit
    elif choice == "8":

        print("Goodbye!")
        break

    else:
        print("Invalid option!")