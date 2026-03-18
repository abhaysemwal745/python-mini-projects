class Book:
    def __init__(self, id, title, author, is_available=True):
        self.book_id = id
        self.title = title
        self.author = author
        self.is_available = is_available

    def to_dict(self):
        return {
            "id": self.book_id,
            "title": self.title,
            "author": self.author,
            "is_available": self.is_available,
        }

    def display_info(self):
        print(
            f"Book ID:{self.book_id} | Title:{self.title} | Author:{self.author} | Available:{self.is_available}"
        )

    def mark_borrowed(self):
        self.is_available = False

    def mark_returned(self):
        self.is_available = True


class Member:
    def __init__(self, member_id, name, borrowed_books=None):
        self.member_id = member_id
        self.name = name
        self.borrowed_books = borrowed_books or []

    def to_dict(self):
        return {
            "member_id": self.member_id,
            "name": self.name,
            "borrowed_books": self.borrowed_books,
        }

    def display_info(self):
        print(
            f"Member ID:{self.member_id} | Name:{self.name} | Borrowed Book IDs:{self.borrowed_books}"
        )

    def borrow_book(self, book_id):
        self.borrowed_books.append(book_id)

    def return_book(self, book_id):
        self.borrowed_books.remove(book_id)
