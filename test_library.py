
import pytest

from library import Library


# Test Data
@pytest.fixture
def lib():
    library = Library()

    library.add_book(1, "Python Basics", "Smith")
    library.add_book(2, "Machine Learning", "Brown")
    library.add_book(3, "Database Systems", "Lee")

    library.register_user(1, "Student")
    library.register_user(2, "Teacher")

    return library


# TC-01: Add book
@pytest.mark.smoke
@pytest.mark.regression
def test_add_book(lib):
    assert lib.add_book(4, "Cybersecurity", "John")
    assert lib.count_books() == 4
    assert lib.get_book(4)["title"] == "Cybersecurity"


# TC-02: Duplicate book
@pytest.mark.regression
def test_duplicate_book(lib):
    assert lib.add_book(1, "Python", "Smith") is False
    assert lib.count_books() == 3


# TC-03: Remove book
@pytest.mark.regression
def test_remove_book(lib):
    assert lib.remove_book(2) is True
    assert lib.get_book(2) is None


# TC-04: Update book
@pytest.mark.regression
def test_update_book(lib):
    assert lib.update_title(1, "Advanced Python")
    assert lib.update_author(1, "David")
    assert lib.get_book(1)["title"] == "Advanced Python"
    assert lib.get_book(1)["author"] == "David"


# TC-05: Search book
@pytest.mark.smoke
@pytest.mark.regression
def test_search_book(lib):
    assert len(lib.search_by_title("python")) == 1
    assert len(lib.search_by_author("smith")) == 1
    assert len(lib.search_by_title("Unknown")) == 0


# TC-06: Register user
@pytest.mark.smoke
@pytest.mark.regression
def test_register_user(lib):
    assert lib.register_user(3, "Admin")
    assert lib.get_user(3) == "Admin"
    assert lib.count_users() == 3


# TC-07: Borrow book
@pytest.mark.smoke
@pytest.mark.regression
def test_borrow_book(lib):
    assert lib.borrow_book(1, 1) is True
    assert lib.is_available(1) is False
    assert len(lib.borrowed_books()) == 1
    assert len(lib.user_borrowed_books(1)) == 1


# TC-08: Double borrowing
@pytest.mark.regression
def test_double_borrow(lib):
    assert lib.borrow_book(1, 1) is True
    assert lib.borrow_book(1, 2) is False


# TC-09: Return book
@pytest.mark.smoke
@pytest.mark.regression
def test_return_book(lib):
    assert lib.borrow_book(1, 1)
    assert lib.return_book(1) is True
    assert lib.is_available(1) is True
    assert len(lib.borrowed_books()) == 0


# TC-10: Remove user and list data
@pytest.mark.regression
def test_remove_user(lib):
    assert lib.remove_user(2) is True
    assert lib.get_user(2) is None
    assert len(lib.list_users()) == 1
    assert len(lib.list_books()) == 3
    assert len(lib.available_books()) == 3



# TC-11: Invalid book data
@pytest.mark.regression
def test_invalid_book_data(lib):
    assert lib.add_book(4, "", "Smith") is False
    assert lib.add_book(4, "Python", "") is False
    assert lib.remove_book(999) is False
    assert lib.update_title(999, "New") is False
    assert lib.update_title(1, "") is False
    assert lib.update_author(999, "New") is False
    assert lib.update_author(1, "") is False


# TC-12: Invalid user data
@pytest.mark.regression
def test_invalid_user_data(lib):
    assert lib.register_user(1, "Duplicate") is False
    assert lib.register_user(3, "") is False
    assert lib.remove_user(999) is False
    assert lib.get_user(999) is None


# TC-13: Invalid borrowing
@pytest.mark.regression
def test_invalid_borrowing(lib):
    assert lib.borrow_book(999, 1) is False
    assert lib.borrow_book(1, 999) is False
    assert lib.is_available(999) is False


# TC-14: Invalid return
@pytest.mark.regression
def test_invalid_return(lib):
    assert lib.return_book(999) is False
    assert lib.return_book(1) is False


# TC-15: Borrowed book protection
@pytest.mark.regression
def test_borrowed_book_protection(lib):
    assert lib.borrow_book(1, 1) is True
    assert lib.remove_book(1) is False
    assert lib.remove_user(1) is False
    assert len(lib.available_books()) == 2
    assert lib.return_book(1) is True
    assert lib.remove_user(1) is True

# Intentional CI failure
@pytest.mark.regression
def test_intentional_failure():
    assert 1 == 2
