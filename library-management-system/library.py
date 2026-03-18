import json, os
from models import Book, Member

filename = "library.json"

if not os.path.exists(filename):
    with open(filename, "w") as f:
        json.dump({"books": [], "members": []}, f)


class Library:
    def __init__(self):
        self.members = []
        self.books = []

    def save(self):
        with open(filename, "w") as f:
            json.dump(
                {
                    "books": [b.to_dict() for b in self.books],
                    "members": [m.to_dict() for m in self.members],
                },
                f,
                indent=2,
            )

    def load(self):
        with open(filename, "r") as f:
            data = json.load(f)
        for b in data["books"]:
            self.books.append(Book(b["id"], b["title"], b["author"], b["is_available"]))
        for m in data["members"]:
            self.members.append(Member(m["member_id"], m["name"], m["borrowed_books"]))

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
                        member.borrow_book(book.book_id)
                        book.mark_borrowed()
                        self.save()
                        return "Book Borrowed."
                return "Book Unavailable."
        return "No member found."

    def return_book(self, member_id, book_title):
        for member in self.members:
            if member.member_id == member_id:
                for book in self.books:
                    if (
                        book.title == book_title
                        and book.book_id in member.borrowed_books
                    ):
                        member.return_book(book.book_id)
                        book.mark_returned()
                        self.save()
                        return "Book Returned."
        return "Invalid Book Name or Member."

    def show_books(self):
        if not self.books:
            print("No books in library.")
            return
        for book in self.books:
            book.display_info()

    def show_members(self):
        if not self.members:
            print("No members in library.")
            return
        for member in self.members:
            member.display_info()
