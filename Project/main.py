from library_system.library_system import Library, Book, Member
 
def main():
    library = Library()
 
    while True:
        print("\nLibrary Management System Menu:")
        print("1. Add Book")
        print("2. Add Member")
        print("3. Borrow Book")
        print("4. Return Book")
        print("5. Search Book by Title")
        print("6. Search Book by Author")
        print("7. List All Books (by Title)")
        print("8. List All Books (by Author)")
        print("9. Save Backup")
        print("10. Load Backup")
        print("11. Exit")
 
        choice = input("Enter choice: ")
 
        if choice == "1":
            title = input("Enter book title: ")
            author = input("Enter book author: ")
            print(library.add_book(Book(title, author)))
 
        elif choice == "2":
            name = input("Enter member name: ")
            print(library.add_member(Member(name)))
 
        elif choice == "3":
            member = input("Enter member name: ")
            title = input("Enter book title: ")
            print(library.borrow_book(member_name, title))
 
        elif choice == "4":
            member = input("Enter member name: ")
            title = input("Enter book title: ")
            print(library.return_book(member_name, title))
 
        elif choice == "5":
            title = input("Enter title to search: ")
            book = library.search_book_by_title(title)
            print(book if book else "Book not found")
 
        elif choice == "6":
            author = input("Enter author to search: ")
            books = library.search_books_by_author(author)
            print(books if books else "No books found")
 
        elif choice == "7":
            library.list_books_by_title()
 
        elif choice == "8":
            library.list_books_by_author()
 
        elif choice == "9":
            print(library.backup_to_file())
 
        elif choice == "10":
            print(library.load_backup())
 
        elif choice == "11":
            print("Exiting system.")
            break
 
        else:
            print("Invalid choice. Try again.")
 
if __name__ == "__main__":
    main()