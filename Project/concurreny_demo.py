# concurrency_demo.py
import threading
import time
from library_system.library_system import Library, Book, Member

def borrow_books(library, member_name, book_title):
    result = library.borrow_book(member_name, book_title)
    print(f"[{member_name}] {result}")
    time.sleep(1)

def return_books(library, member_name, book_title):
    result = library.return_book(member_name, book_title)
    print(f"[{member_name}] {result}")
    time.sleep(1)

def main():
    library = Library()
    library.add_book(Book("Data Science", "Smith", 1))
    library.add_member(Member("Alice"))
    library.add_member(Member("Bob"))

    t1 = threading.Thread(target=borrow_books, args=(library, "Alice", "Data Science"))
    t2 = threading.Thread(target=borrow_books, args=(library, "Bob", "Data Science"))
    t3 = threading.Thread(target=return_books, args=(library, "Alice", "Data Science"))

    t1.start()
    t2.start()
    t1.join()   # wait until Alice borrows
    t3.start()  # return book after Alice borrowed
    t2.join()
    t3.join()

if __name__ == "__main__":
    main()
