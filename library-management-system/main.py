from library import Library
from models import Book, Member

library = Library()
library.load()


# MENU FNS =====================================
def add_book_menu():
    book_id = int(input("Enter Book ID: "))
    title = input("Enter Book Title: ")
    author = input("Enter Author Name: ")

    book = Book(book_id, title, author)
    library.add_book(book)
    library.save()

    print("Book added successfully.")


def register_member_menu():
    member_id = int(input("Enter Member ID: "))
    name = input("Enter Member Name: ")

    member = Member(member_id, name)
    library.register_member(member)
    library.save()

    print("Member registered successfully.")


def borrow_book_menu():
    member_id = int(input("Enter Member ID: "))
    title = input("Enter Book Title: ")

    result = library.borrow_book(member_id, title)
    print(result)


def return_book_menu():
    member_id = int(input("Enter Member ID: "))
    title = input("Enter Book Title: ")

    result = library.return_book(member_id, title)
    print(result)


def show_books_menu():
    library.show_books()


def show_members_menu():
    library.show_members()


# MENU========================================
while True:

    print("\n----- Library Menu -----")
    print("1. Add Book")
    print("2. Register Member")
    print("3. Borrow Book")
    print("4. Return Book")
    print("5. Show Books")
    print("6. Show Members")
    print("7. Exit")

    choice = input("Enter your choice: ")

    match choice:
        case "1":
            add_book_menu()
        case "2":
            register_member_menu()
        case "3":
            borrow_book_menu()
        case "4":
            return_book_menu()
        case "5":
            show_books_menu()
        case "6":
            show_members_menu()
        case "7":
            print("Exiting program...")
            break
        case _:
            print("Invalid choice.")
