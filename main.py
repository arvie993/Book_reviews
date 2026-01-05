from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column
from sqlalchemy import Integer, String, Float, Text
import requests

'''
Red underlines? Install the required packages first: 
Open the Terminal in PyCharm (bottom left). 

On Windows type:
python -m pip install -r requirements.txt

On MacOS type:
pip3 install -r requirements.txt

This will install the packages from requirements.txt for this project.
'''


def fetch_book_metadata(isbn):
    """Fetch book metadata from Open Library API using ISBN"""
    if not isbn:
        return {}
    
    # Clean the ISBN (remove hyphens and spaces)
    clean_isbn = isbn.replace("-", "").replace(" ", "").strip()
    
    try:
        # Try Open Library Books API first
        url = f"https://openlibrary.org/api/books?bibkeys=ISBN:{clean_isbn}&format=json&jscmd=data"
        response = requests.get(url, timeout=5)
        
        if response.status_code == 200:
            data = response.json()
            key = f"ISBN:{clean_isbn}"
            
            if key in data:
                book_data = data[key]
                
                # Extract subjects (up to 5)
                subjects = []
                if 'subjects' in book_data:
                    subjects = [s['name'] for s in book_data['subjects'][:5]]
                
                return {
                    'publisher': book_data.get('publishers', [{}])[0].get('name', '') if book_data.get('publishers') else '',
                    'publish_year': book_data.get('publish_date', ''),
                    'page_count': book_data.get('number_of_pages', 0) or 0,
                    'description': book_data.get('notes', '') or (book_data.get('excerpts', [{}])[0].get('text', '') if book_data.get('excerpts') else ''),
                    'subjects': ', '.join(subjects),
                    'cover_id': book_data.get('cover', {}).get('medium', ''),
                }
        
        # Fallback: Try Open Library Search API
        search_url = f"https://openlibrary.org/search.json?isbn={clean_isbn}&limit=1"
        search_response = requests.get(search_url, timeout=5)
        
        if search_response.status_code == 200:
            search_data = search_response.json()
            if search_data.get('docs'):
                doc = search_data['docs'][0]
                subjects = doc.get('subject', [])[:5]
                
                return {
                    'publisher': doc.get('publisher', [''])[0] if doc.get('publisher') else '',
                    'publish_year': str(doc.get('first_publish_year', '')),
                    'page_count': doc.get('number_of_pages_median', 0) or 0,
                    'description': '',
                    'subjects': ', '.join(subjects) if subjects else '',
                }
    except Exception as e:
        print(f"Error fetching book metadata: {e}")
    
    return {}


# Create the base class for SQLAlchemy models
class Base(DeclarativeBase):
    pass


# Initialize the SQLAlchemy extension with our base class
db = SQLAlchemy(model_class=Base)

# Create the Flask app
app = Flask(__name__)

# Configure the SQLite database
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///new-books-collection.db"

# Initialize the app with the extension
db.init_app(app)


# Define the Book model/table
class Book(db.Model):
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String(250), unique=True, nullable=False)
    author: Mapped[str] = mapped_column(String(250), nullable=False)
    rating: Mapped[float] = mapped_column(Float, nullable=False)
    isbn: Mapped[str] = mapped_column(String(20), nullable=True)
    # New metadata fields
    publisher: Mapped[str] = mapped_column(String(250), nullable=True)
    publish_year: Mapped[str] = mapped_column(String(50), nullable=True)
    page_count: Mapped[int] = mapped_column(Integer, nullable=True)
    description: Mapped[str] = mapped_column(Text, nullable=True)
    subjects: Mapped[str] = mapped_column(String(500), nullable=True)
    # User notes
    user_notes: Mapped[str] = mapped_column(Text, nullable=True)


# Create the database tables
with app.app_context():
    db.create_all()


# ==================== ROUTES ====================

@app.route('/')
def home():
    """READ - Display all books from the database"""
    result = db.session.execute(db.select(Book).order_by(Book.title))
    all_books = result.scalars().all()
    return render_template("index.html", books=all_books)


@app.route("/add", methods=["GET", "POST"])
def add():
    """CREATE - Add a new book to the database"""
    if request.method == "POST":
        isbn = request.form.get("isbn", "").strip() or None
        
        # Fetch metadata from Open Library if ISBN is provided
        metadata = fetch_book_metadata(isbn) if isbn else {}
        
        new_book = Book(
            title=request.form["title"],
            author=request.form["author"],
            rating=float(request.form["rating"]),
            isbn=isbn,
            publisher=metadata.get('publisher', ''),
            publish_year=metadata.get('publish_year', ''),
            page_count=metadata.get('page_count', 0) or None,
            description=metadata.get('description', ''),
            subjects=metadata.get('subjects', ''),
            user_notes=request.form.get("user_notes", "").strip() or None,
        )
        db.session.add(new_book)
        db.session.commit()
        return redirect(url_for("home"))
    return render_template("add.html")


@app.route("/edit/<int:book_id>", methods=["GET", "POST"])
def edit(book_id):
    """UPDATE - Edit an existing book's rating and notes"""
    book_to_update = db.get_or_404(Book, book_id)
    if request.method == "POST":
        book_to_update.rating = float(request.form["rating"])
        book_to_update.user_notes = request.form.get("user_notes", "").strip() or None
        db.session.commit()
        return redirect(url_for("home"))
    return render_template("edit.html", book=book_to_update)


@app.route("/delete/<int:book_id>")
def delete(book_id):
    """DELETE - Remove a book from the database"""
    book_to_delete = db.get_or_404(Book, book_id)
    db.session.delete(book_to_delete)
    db.session.commit()
    return redirect(url_for("home"))


if __name__ == "__main__":
    app.run(debug=True)

