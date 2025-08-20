from collections import deque
import threading
import os
 
# ------------------------------
# Book Class
# ------------------------------
class Book:
    def __init__(self, title, author, total_copies=1):
        self.title = title
        self.author = author
        self.total_copies = total_copies
        self.borrowed_count = 0
        self.request_queue = deque()
 
    def is_available(self):
        """Check if at least one copy is available."""
        return self.borrowed_count < self.total_copies
 
    def borrow(self, member_name):
        """Borrow book if available, else enqueue request."""
        if self.is_available():
            self.borrowed_count += 1
            return f"{member_name} borrowed {self.title}"
        else:
            self.request_queue.append(member_name)
            return f"No copies available. {member_name} added to waitlist."
 
    def return_book(self, member_name):
        """Return book and assign to next in queue if any."""
        if self.borrowed_count == 0:
            raise Exception("No copies are currently borrowed")
        self.borrowed_count -= 1
        if self.request_queue:
            next_member = self.request_queue.popleft()
            self.borrowed_count += 1
            return f"{member_name} returned {self.title}. Assigned to {next_member}."
        return f"{member_name} returned {self.title}."
 
 
# ------------------------------
# Member Class
# ------------------------------
class Member:
    def __init__(self, name):
        self.name = name
        self.borrowed_books = []
 
    def borrow_book(self, book: Book):
        result = book.borrow(self.name)
        if "borrowed" in result:
            self.borrowed_books.append(book.title)
        return result
 
    def return_book(self, book: Book):
        if book.title not in self.borrowed_books:
            raise Exception("Book not borrowed by member")
        self.borrowed_books.remove(book.title)
        return book.return_book(self.name)
 
 
# ------------------------------
# Binary Search Tree for Books
# ------------------------------
class BSTNode:
    def __init__(self, book: Book):
        self.book = book
        self.left = None
        self.right = None
 
 
class BookBST:
    def __init__(self):
        self.root = None
 
    def insert(self, book: Book):
        if not self.root:
            self.root = BSTNode(book)
        else:
            self._insert(self.root, book)
 
    def _insert(self, node, book: Book):
        if book.title < node.book.title:
            if node.left:
                self._insert(node.left, book)
            else:
                node.left = BSTNode(book)
        else:
            if node.right:
                self._insert(node.right, book)
            else:
                node.right = BSTNode(book)
 
    def search(self, title):
        return self._search(self.root, title)
 
    def _search(self, node, title):
        if not node:
            return None
        if node.book.title == title:
            return node.book
        elif title < node.book.title:
            return self._search(node.left, title)
        else:
            return self._search(node.right, title)
 
 
# ------------------------------
# Library Class
# ------------------------------
class Library:
    def __init__(self):
        self.books = BookBST()
        self.members = {}
        self.lock = threading.Lock()
 
    def add_book(self, book: Book):
        self.books.insert(book)
 
    def add_member(self, member: Member):
        self.members[member.name] = member
 
    def borrow_book(self, member_name, book_title):
        with self.lock:
            book = self.books.search(book_title)
            if not book:
                raise Exception("Book not found")
            member = self.members.get(member_name)
            if not member:
                raise Exception("Member not found")
            return member.borrow_book(book)
 
    def return_book(self, member_name, book_title):
        with self.lock:
            book = self.books.search(book_title)
            if not book:
                raise Exception("Book not found")
            member = self.members.get(member_name)
            if not member:
                raise Exception("Member not found")
            return member.return_book(book)
 
    def search_book(self, title):
        book = self.books.search(title)
        if not book:
            return "Book not found"
        available = book.total_copies - book.borrowed_count
        return f"{book.title} by {book.author}, Available: {available}/{book.total_copies}"
 
    def search_book_by_title(self, title):
        """Search a book by title and return formatted info if found."""
        book = self.books.search(title)
        if not book:
            return None
        available = book.total_copies - book.borrowed_count
        return f"{book.title} by {book.author}, Available: {available}/{book.total_copies}"
 
    def search_books_by_author(self, author):
        """Return list of all books by a given author."""
        results = []
        self._traverse_by_author(self.books.root, author, results)
        return results
 
    def _traverse_by_author(self, node, author, results):
        if not node:
            return
        if node.book.author.lower() == author.lower():
            available = node.book.total_copies - node.book.borrowed_count
            results.append(f"{node.book.title} by {node.book.author}, Available: {available}/{node.book.total_copies}")
        self._traverse_by_author(node.left, author, results)
        self._traverse_by_author(node.right, author, results)
 
    def list_books_by_title(self):
        """Return all books sorted by title."""
        books = []
        self._inorder_traversal(self.books.root, books)
        return [f"{b.title} by {b.author}, Copies: {b.total_copies}, Borrowed: {b.borrowed_count}" for b in books]
 
    def _inorder_traversal(self, node, books):
        if node:
            self._inorder_traversal(node.left, books)
            books.append(node.book)
            self._inorder_traversal(node.right, books)
 
    def list_books_by_author(self):
        """Return all books sorted by author."""
        books = []
        self._inorder_traversal(self.books.root, books)
        books.sort(key=lambda b: b.author.lower())
        return [f"{b.title} by {b.author}, Copies: {b.total_copies}, Borrowed: {b.borrowed_count}" for b in books]
    
    def backup_to_file(self, filename="library_backup.txt"):
        """Save library state to a file."""
        with open(filename, "a", encoding="utf-8") as f:
            for member in self.members.values():
                f.write(f"Member: {member.name}, Borrowed: {member.borrowed_books}\n")
                self._backup_books(self.books.root, f)
 
    def _backup_books(self, node, file_handle):
        if node:
            file_handle.write(f"Book: {node.book.title}, Author: {node.book.author}, "
                              f"Copies: {node.book.total_copies}, Borrowed: {node.book.borrowed_count}\n")
            self._backup_books(node.left, file_handle)
            self._backup_books(node.right, file_handle)
 
    
 
    def load_backup(self, filename="library_backup.txt"):
        """Load data back from file (simplified version)."""
        if not os.path.exists(filename):
            return "No backup file found."
        with open(filename, "r", encoding="utf-8") as f:
            return f.read()