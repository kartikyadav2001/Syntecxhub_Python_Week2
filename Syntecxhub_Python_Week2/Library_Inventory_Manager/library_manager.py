import json
import os

DATA_FILE = "library.json"

class Book:
    def __init__(self, book_id, title, author):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.issued = False

    def to_dict(self):
        return self.__dict__

class Library:
    def __init__(self):
        self.books = {}
        self.load_data()

    def load_data(self):
        if os.path.exists(DATA_FILE):
            with open(DATA_FILE, "r") as f:
                data = json.load(f)
                for b in data:
                    book = Book(b["book_id"], b["title"], b["author"])
                    book.issued = b["issued"]
                    self.books[b["book_id"]] = book

    def save_data(self):
        with open(DATA_FILE, "w") as f:
            json.dump([b.to_dict() for b in self.books.values()], f, indent=4)

    def add_book(self):
        bid = input("Book ID: ")
        title = input("Title: ")
        author = input("Author: ")
        self.books[bid] = Book(bid, title, author)
        self.save_data()
        print("✅ Book added")

    def search(self):
        keyword = input("Search by title/author: ").lower()
        for b in self.books.values():
            if keyword in b.title.lower() or keyword in b.author.lower():
                print(b.book_id, b.title, b.author, "Issued" if b.issued else "Available")

    def issue_book(self):
        bid = input("Book ID: ")
        if bid in self.books and not self.books[bid].issued:
            self.books[bid].issued = True
            self.save_data()
            print("✅ Book issued")
        else:
            print("❌ Not available")

    def return_book(self):
        bid = input("Book ID: ")
        if bid in self.books:
            self.books[bid].issued = False
            self.save_data()
            print("✅ Book returned")

    def report(self):
        total = len(self.books)
        issued = sum(1 for b in self.books.values() if b.issued)
        print(f"Total Books: {total}")
        print(f"Issued Books: {issued}")

def main():
    lib = Library()
    while True:
        print("\n1.Add 2.Search 3.Issue 4.Return 5.Report 6.Exit")
        ch = input("Choose: ")
        if ch == "1":
            lib.add_book()
        elif ch == "2":
            lib.search()
        elif ch == "3":
            lib.issue_book()
        elif ch == "4":
            lib.return_book()
        elif ch == "5":
            lib.report()
        elif ch == "6":
            break

if __name__ == "__main__":
    main()
