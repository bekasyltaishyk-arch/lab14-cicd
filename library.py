
class Library:

    def __init__(self):
        self.books = {}
        self.users = {}

    # 1. Кітап қосу
    def add_book(self, book_id, title, author):
        if book_id in self.books or not title or not author:
            return False

        self.books[book_id] = {
            "title": title,
            "author": author,
            "available": True,
            "borrower": None
        }
        return True

    # 2. Кітапты өшіру
    def remove_book(self, book_id):
        if book_id not in self.books:
            return False
        if not self.books[book_id]["available"]:
            return False
        del self.books[book_id]
        return True

    # 3. Кітапты алу
    def get_book(self, book_id):
        return self.books.get(book_id)

    # 4. Кітап атауын өзгерту
    def update_title(self, book_id, title):
        if book_id not in self.books or not title:
            return False
        self.books[book_id]["title"] = title
        return True

    # 5. Авторды өзгерту
    def update_author(self, book_id, author):
        if book_id not in self.books or not author:
            return False
        self.books[book_id]["author"] = author
        return True

    # 6. Атауы бойынша іздеу
    def search_by_title(self, title):
        return [
            book for book in self.books.values()
            if title.lower() in book["title"].lower()
        ]

    # 7. Автор бойынша іздеу
    def search_by_author(self, author):
        return [
            book for book in self.books.values()
            if author.lower() in book["author"].lower()
        ]

    # 8. Барлық кітаптар
    def list_books(self):
        return list(self.books.values())

    # 9. Кітаптар саны
    def count_books(self):
        return len(self.books)

    # 10. Пайдаланушыны тіркеу
    def register_user(self, user_id, name):
        if user_id in self.users or not name:
            return False
        self.users[user_id] = name
        return True

    # 11. Пайдаланушыны алу
    def get_user(self, user_id):
        return self.users.get(user_id)

    # 12. Пайдаланушыны өшіру
    def remove_user(self, user_id):
        if user_id not in self.users:
            return False
        if self.user_borrowed_books(user_id):
            return False
        del self.users[user_id]
        return True

    # 13. Пайдаланушылар тізімі
    def list_users(self):
        return list(self.users.values())

    # 14. Пайдаланушылар саны
    def count_users(self):
        return len(self.users)

    # 15. Кітапты қарызға алу
    def borrow_book(self, book_id, user_id):
        if book_id not in self.books:
            return False
        if user_id not in self.users:
            return False
        if not self.books[book_id]["available"]:
            return False

        self.books[book_id]["available"] = False
        self.books[book_id]["borrower"] = user_id
        return True

    # 16. Кітапты қайтару
    def return_book(self, book_id):
        if book_id not in self.books:
            return False
        if self.books[book_id]["available"]:
            return False

        self.books[book_id]["available"] = True
        self.books[book_id]["borrower"] = None
        return True

    # 17. Кітаптың қолжетімділігі
    def is_available(self, book_id):
        if book_id not in self.books:
            return False
        return self.books[book_id]["available"]

    # 18. Қолжетімді кітаптар
    def available_books(self):
        return [
            book for book in self.books.values()
            if book["available"]
        ]

    # 19. Қарызға алынған кітаптар
    def borrowed_books(self):
        return [
            book for book in self.books.values()
            if not book["available"]
        ]

    # 20. Пайдаланушы алған кітаптар
    def user_borrowed_books(self, user_id):
        return [
            book for book in self.books.values()
            if book["borrower"] == user_id
        ]


if __name__ == "__main__":
    library = Library()

    library.add_book(1, "Python Basics", "Smith")
    library.add_book(2, "Machine Learning", "Brown")
    library.add_book(3, "Database Systems", "Lee")

    library.register_user(1, "Student")

    print("Library Management System v1.0")
    print("Books:", library.count_books())
    print("Users:", library.count_users())
    print("Available books:", len(library.available_books()))
    print("System is working successfully!")
