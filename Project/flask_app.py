from flask import Flask, render_template, request, redirect, url_for, jsonify, flash
from library_system.library_system import Library, Book, Member
 
app = Flask(__name__)
app.secret_key = "replace-this-with-a-secure-key"  # for flash messages
 
# single Library instance used by the app (in-memory)
library = Library()
 
# optional: pre-load a couple of sample books (comment out if you don't want)
try:
    library.add_book(Book("Python", "Guido", 20))
    library.add_book(Book("Palace of Illusion", "Chitra Banerjee Divakaruni", 10))
except Exception:
    # ignore if duplicates inserted when server reloads in dev
    pass
 
# Home - list books by title
@app.route("/")
def index():
    books = library.list_books_by_title()
    return render_template("index.html", books=books)
 
# Add book form + handler
@app.route("/books/add", methods=["GET", "POST"])
def add_book():
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        author = request.form.get("author", "").strip()
        copies = int(request.form.get("copies", "1"))
        if not title or not author:
            flash("Title and author are required.", "danger")
            return redirect(url_for("add_book"))
        library.add_book(Book(title, author, copies))
        flash(f"Book '{title}' added.", "success")
        return redirect(url_for("index"))
    return render_template("add_book.html")
 
# Add member form + handler
@app.route("/members/add", methods=["GET", "POST"])
def add_member():
    if request.method == "POST":
        name = request.form.get("name", "").strip()
        if not name:
            flash("Member name is required.", "danger")
            return redirect(url_for("add_member"))
        library.add_member(Member(name))
        flash(f"Member '{name}' added.", "success")
        return redirect(url_for("index"))
    return render_template("add_member.html")
 
# Borrow book (supports form submit and AJAX)
@app.route("/borrow", methods=["POST"])
def borrow():
    member = request.form.get("member", "").strip()
    title = request.form.get("title", "").strip()
    if not member or not title:
        msg = "Member and title are required."
        if request.is_json:
            return jsonify({"ok": False, "msg": msg}), 400
        flash(msg, "danger")
        return redirect(url_for("index"))
    try:
        result = library.borrow_book(member, title)
        if request.is_json:
            return jsonify({"ok": True, "msg": result})
        flash(result, "success")
    except Exception as e:
        if request.is_json:
            return jsonify({"ok": False, "msg": str(e)}), 400
        flash(str(e), "danger")
    return redirect(url_for("index"))
 
# Return book (supports form submit and AJAX)
@app.route("/return", methods=["POST"])
def return_book():
    member = request.form.get("member", "").strip()
    title = request.form.get("title", "").strip()
    if not member or not title:
        msg = "Member and title are required."
        if request.is_json:
            return jsonify({"ok": False, "msg": msg}), 400
        flash(msg, "danger")
        return redirect(url_for("index"))
    try:
        result = library.return_book(member, title)
        if request.is_json:
            return jsonify({"ok": True, "msg": result})
        flash(result, "success")
    except Exception as e:
        if request.is_json:
            return jsonify({"ok": False, "msg": str(e)}), 400
        flash(str(e), "danger")
    return redirect(url_for("index"))
 
# Search by title
@app.route("/search/title", methods=["GET", "POST"])
def search_title():
    result = None
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        if title:
            result = library.search_book_by_title(title)
            # library.search_book_by_title returns a string (or None) in your existing code
    return render_template("search_title.html", result=result)
 
# Search by author
@app.route("/search/author", methods=["GET", "POST"])
def search_author():
    results = None
    if request.method == "POST":
        author = request.form.get("author", "").strip()
        if author:
            results = library.search_books_by_author(author)  # returns list of strings
    return render_template("search_author.html", results=results)
 
# List by author
@app.route("/books/by-author")
def books_by_author():
    books = library.list_books_by_author()
    return render_template("books_by_author.html", books=books)
 
# Backup (save to file)
@app.route("/backup", methods=["POST"])
def backup():
    filename = request.form.get("filename", "library_backup.txt")
    library.backup_to_file(filename)
    flash(f"Library backed up to {filename}.", "success")
    return redirect(url_for("index"))
 
# Load backup (restore from file, no raw contents shown)
@app.route("/load-backup", methods=["POST"])
def load_backup():
    filename = request.form.get("filename", "library_backup.txt")
    try:
        library.load_backup(filename)
        flash(f"Library data loaded from {filename}.", "success")
    except FileNotFoundError:
        flash("No backup file found.", "danger")
    return redirect(url_for("index"))
 
# Minimal API endpoint to fetch current book list (JSON)
@app.route("/api/books")
def api_books():
    books = library.list_books_by_title()
    return jsonify({"books": books})
 
if __name__ == "__main__":
    # debug=True only for development
    app.run(debug=True, port=5000)