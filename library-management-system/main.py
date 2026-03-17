class Book:
    def __init__(self, id, title, author):
        self.book_id = id
        self.title = title
        self.author = author
        self.is_available = True

    def display_info(self):
        print(
            f"Book ID:{self.book_id}, Title:{self.title}, Author:{self.author}, Available:{self.is_available}",
        )

    def mark_borrowed(self):
        self.is_available = False

    def mark_returned(self):
        self.is_available = True


class Member:
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.borrowed_books = []

    def borrow_book(self, book):
        self.borrowed_books.append(book)

    def return_book(self, book):
        self.borrowed_books.remove(book)


class Library:
    def __init__(self):
        self.members = []
        self.books = []

    def add_book(self, book):
        self.books.append(book)

    def register_member(self, member):
        self.members.append(member)

    def search_book(self, search_title):
        for book in self.books:
            if book.title == search_title:
                return book
        return None

    def borrow_book(self, member_id, book_title):

        for member in self.members:
            if member.member_id == member_id:

                for book in self.books:
                    if book.title == book_title and book.is_available:
                        member.borrow_book(book)
                        book.mark_borrowed()
                        return "Book Borrowed."

                return "Book Unavailable."
        return "No member found."

    def return_book(self, member_id, book_title):
        for member in self.members:
            if member.member_id == member_id:

                for book in self.books:
                    if book.title == book_title and book in member.borrowed_books:
                        member.return_book(book)
                        book.mark_returned()
                        return "Book Returned."

        return "Invalid Book Name or Member."

    def show_books(self):
        for book in self.books:
            book.display_info()


# use
book1 = Book(101, "DSA", "Rohit Sen")
book2 = Book(102, "MS SQL SERVER", "Sandeep B")

member1 = Member(1001, "Abhay")
member2 = Member(1002, "Salman")

library = Library()
library.register_member(member1)
library.register_member(member2)

library.add_book(book1)
library.add_book(book2)

library.show_books()
