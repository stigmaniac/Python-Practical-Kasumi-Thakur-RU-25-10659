# Name: Kasumi Thakur
# Roll Number: RU-25-10659
# Unit: 3
# Question: 3.3 - OOP Library Management Capstone

from datetime import date, timedelta

class Book:
    def __init__(self, isbn, title, author):
        if not self.validate_isbn(isbn):
            raise ValueError("ISBN must contain 10 or 13 digits (hyphens allowed).")
        self.isbn = isbn
        self.title = title
        self.author = author
        self.available = True

    @staticmethod
    def validate_isbn(isbn):
        digits = isbn.replace("-", "")
        return digits.isdigit() and len(digits) in (10, 13)

class Member:
    def __init__(self, member_id, name):
        self.member_id = member_id
        self.name = name
        self.borrowed = {}  # ISBN -> due date
        self.fine_balance = 0.0

class Library:
    default_loan_days = 14
    fine_per_day = 5

    def __init__(self):
        self.books = {}
        self.members = {}
        self.transactions = []

    @classmethod
    def set_loan_days(cls, days):
        if days <= 0:
            raise ValueError("Loan days must be positive.")
        cls.default_loan_days = days

    def add_book(self, book):
        self.books[book.isbn] = book

    def add_member(self, member):
        self.members[member.member_id] = member

    def search(self, query):
        query = query.lower()
        return [book for book in self.books.values()
                if query in book.title.lower() or query in book.author.lower()]

    def issue_book(self, member_id, isbn):
        member = self.members.get(member_id)
        book = self.books.get(isbn)
        if not member or not book:
            raise ValueError("Member or book not found.")
        if not book.available:
            raise ValueError("Book is currently unavailable.")
        if len(member.borrowed) >= 3:
            raise ValueError("Borrowing limit reached (maximum 3 books).")
        due = date.today() + timedelta(days=self.default_loan_days)
        member.borrowed[isbn] = due
        book.available = False
        self.transactions.append(f"{date.today()}: {member.name} borrowed {book.title}")
        print(f"Book issued. Due date: {due}")

    def return_book(self, member_id, isbn, return_date=None):
        member = self.members.get(member_id)
        book = self.books.get(isbn)
        if not member or not book or isbn not in member.borrowed:
            raise ValueError("This book is not borrowed by the given member.")
        return_date = return_date or date.today()
        due = member.borrowed.pop(isbn)
        late_days = max(0, (return_date - due).days)
        fine = late_days * self.fine_per_day
        member.fine_balance += fine
        book.available = True
        self.transactions.append(f"{return_date}: {member.name} returned {book.title}; fine Rs.{fine}")
        print(f"Book returned. Late days: {late_days}; fine: Rs. {fine}")

def main():
    library = Library()
    library.add_book(Book("9780131103627", "The C Programming Language", "Kernighan"))
    library.add_book(Book("9780132350884", "Clean Code", "Robert Martin"))
    library.add_book(Book("9781491957660", "Learning Python", "Mark Lutz"))
    library.add_member(Member("M101", "Kasumi"))

    while True:
        print("\n--- LIBRARY MENU ---")
        print("1. Search books  2. Issue book  3. Return book")
        print("4. Show member details  5. Show transaction log  0. Exit")
        choice = input("Choose: ").strip()
        try:
            if choice == "0":
                break
            elif choice == "1":
                query = input("Enter title or author: ")
                results = library.search(query)
                for book in results:
                    print(book.isbn, "-", book.title, "by", book.author,
                          "| Available:", book.available)
                if not results:
                    print("No matching books.")
            elif choice == "2":
                library.issue_book(input("Member ID: "), input("ISBN: "))
            elif choice == "3":
                library.return_book(input("Member ID: "), input("ISBN: "))
            elif choice == "4":
                member_id = input("Member ID: ")
                member = library.members.get(member_id)
                if member:
                    print("Name:", member.name)
                    print("Borrowed ISBNs:", member.borrowed)
                    print("Fine balance: Rs.", member.fine_balance)
                else:
                    print("Member not found.")
            elif choice == "5":
                print("\n".join(library.transactions) if library.transactions else "No transactions.")
            else:
                print("Invalid choice.")
        except ValueError as error:
            print("Error:", error)

if __name__ == "__main__":
    main()
