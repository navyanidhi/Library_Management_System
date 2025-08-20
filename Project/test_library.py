# test_library.py
import pytest
from library_system.library_system import Library, Book, Member

@pytest.fixture
def sample_library():
    lib = Library()
    lib.add_book(Book("Python 101", "Guido", 2))
    lib.add_book(Book("AI Basics", "John", 1))
    lib.add_member(Member("Alice"))
    lib.add_member(Member("Bob"))
    return lib

def test_add_and_search_book(sample_library):
    book = sample_library.search_book_by_title("Python 101")
    assert book is not None
    assert book.title == "Python 101"
    assert book.author == "Guido"

def test_borrow_book(sample_library):
    result = sample_library.borrow_book("Alice", "Python 101")
    assert "borrowed" in result
    book = sample_library.search_book_by_title("Python 101")
    assert book.copies == 1

def test_borrow_when_no_copies(sample_library):
    sample_library.borrow_book("Alice", "AI Basics")
    result = sample_library.borrow_book("Bob", "AI Basics")
    assert "queued" in result

def test_return_book(sample_library):
    sample_library.borrow_book("Alice", "Python 101")
    result = sample_library.return_book("Alice", "Python 101")
    assert "returned" in result
    book = sample_library.search_book_by_title("Python 101")
    assert book.copies == 2

def test_return_book_assigns_to_queue(sample_library):
    sample_library.borrow_book("Alice", "AI Basics")
    sample_library.borrow_book("Bob", "AI Basics")  # queued
    result = sample_library.return_book("Alice", "AI Basics")
    assert "assigned to Bob" in result
