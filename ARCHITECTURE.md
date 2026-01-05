# 🏗️ Architecture Documentation

> Technical architecture and design decisions for the Bookshelf application.

---

## 📐 System Overview

```
┌─────────────────────────────────────────────────────────────────┐
│                        CLIENT (Browser)                         │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────────┐  │
│  │   HTML5     │  │   CSS3      │  │     JavaScript          │  │
│  │  Templates  │  │  Styling    │  │  Theme Toggle + Covers  │  │
│  └─────────────┘  └─────────────┘  └─────────────────────────┘  │
└──────────────────────────┬──────────────────────────────────────┘
                           │ HTTP Requests
                           ▼
┌─────────────────────────────────────────────────────────────────┐
│                      SERVER (Flask)                             │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │                     Routes                               │   │
│  │  GET  /          → Home (list all books)                │   │
│  │  GET  /add       → Add book form                        │   │
│  │  POST /add       → Create new book                      │   │
│  │  GET  /edit/<id> → Edit rating form                     │   │
│  │  POST /edit/<id> → Update book rating                   │   │
│  │  GET  /delete/<id> → Delete book                        │   │
│  └─────────────────────────────────────────────────────────┘   │
│                           │                                     │
│                           ▼                                     │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │                  SQLAlchemy ORM                          │   │
│  │           Model: Book (id, title, author, rating, isbn) │   │
│  └─────────────────────────────────────────────────────────┘   │
└──────────────────────────┬──────────────────────────────────────┘
                           │
                           ▼
┌─────────────────────────────────────────────────────────────────┐
│                    DATABASE (SQLite)                            │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │  Table: book                                             │   │
│  │  ├── id (INTEGER, PRIMARY KEY, AUTO INCREMENT)          │   │
│  │  ├── title (VARCHAR 250, NOT NULL, UNIQUE)              │   │
│  │  ├── author (VARCHAR 250, NOT NULL)                     │   │
│  │  ├── rating (FLOAT, NOT NULL)                           │   │
│  │  └── isbn (VARCHAR 20, NULLABLE)                        │   │
│  └─────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────┘

External API Integration:
┌─────────────────────────────────────────────────────────────────┐
│                  Open Library API                               │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │  GET covers.openlibrary.org/b/isbn/{isbn}-M.jpg         │   │
│  │  GET openlibrary.org/search.json?title={title}          │   │
│  └─────────────────────────────────────────────────────────┘   │
└─────────────────────────────────────────────────────────────────┘
```

---

## 🗄️ Database Schema

### Book Table

| Column   | Type         | Constraints                    | Description              |
|----------|--------------|--------------------------------|--------------------------|
| `id`     | INTEGER      | PRIMARY KEY, AUTO INCREMENT    | Unique identifier        |
| `title`  | VARCHAR(250) | NOT NULL, UNIQUE               | Book title               |
| `author` | VARCHAR(250) | NOT NULL                       | Author name              |
| `rating` | FLOAT        | NOT NULL                       | Rating from 0.0 to 10.0  |
| `isbn`   | VARCHAR(20)  | NULLABLE                       | ISBN for cover fetching  |

### SQLAlchemy Model

```python
class Book(db.Model):
    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    title: Mapped[str] = mapped_column(String(250), unique=True, nullable=False)
    author: Mapped[str] = mapped_column(String(250), nullable=False)
    rating: Mapped[float] = mapped_column(Float, nullable=False)
    isbn: Mapped[str] = mapped_column(String(20), nullable=True)
```

---

## 🔀 Application Flow

### 1. Home Page Flow
```
User visits /
    │
    ▼
Flask queries all books (ordered by title)
    │
    ▼
Jinja2 renders index.html with books
    │
    ▼
Browser displays book cards
    │
    ▼
JavaScript attempts to fetch covers for placeholders
```

### 2. Add Book Flow
```
User clicks "Add New Book"
    │
    ▼
GET /add → Renders add.html form
    │
    ▼
User fills form and submits
    │
    ▼
POST /add → Creates Book object
    │
    ▼
SQLAlchemy commits to database
    │
    ▼
Redirect to home page
```

### 3. Edit Rating Flow
```
User clicks "Edit" on a book card
    │
    ▼
GET /edit/<id> → Fetches book, renders edit.html
    │
    ▼
User adjusts rating slider and submits
    │
    ▼
POST /edit/<id> → Updates book.rating
    │
    ▼
SQLAlchemy commits changes
    │
    ▼
Redirect to home page
```

### 4. Delete Book Flow
```
User clicks "Remove" on a book card
    │
    ▼
Browser shows confirmation dialog
    │
    ▼
User confirms
    │
    ▼
GET /delete/<id> → Deletes book from database
    │
    ▼
Redirect to home page
```

---

## 🎨 Frontend Architecture

### CSS Design System

The styling follows a modular CSS custom properties approach:

```
style.css
├── CSS Variables (:root)
│   ├── Colors (primary, secondary, accent, status)
│   ├── Shadows (xs → xl, glow variants)
│   ├── Typography (font families, sizes)
│   ├── Spacing (xs → 3xl)
│   ├── Border radius (sm → full)
│   └── Transitions (fast, base, slow, spring)
│
├── Theme Override ([data-theme="light"])
│
├── Reset & Base Styles
│
├── Layout Components
│   ├── Container
│   ├── Header
│   ├── Stats Bar
│   └── Action Bar
│
├── UI Components
│   ├── Buttons (primary, secondary, ghost, danger)
│   ├── Book Cards
│   ├── Form Elements
│   └── Rating Slider
│
├── State Components
│   ├── Empty State
│   ├── Loading Skeleton
│   └── Theme Toggle
│
├── Utility Classes
│
└── Responsive Breakpoints
    ├── max-width: 768px (tablet)
    └── max-width: 480px (mobile)
```

### JavaScript Responsibilities

| Feature | Implementation |
|---------|----------------|
| Theme Toggle | `localStorage` persistence, DOM class manipulation |
| Book Cover Fallback | Open Library API fetch with error handling |
| Rating Slider | Real-time value and star display update |
| Delete Confirmation | Browser `confirm()` dialog |

---

## 🔌 External API Integration

### Open Library Covers API

**Primary Method (ISBN)**
```
URL: https://covers.openlibrary.org/b/isbn/{ISBN}-M.jpg
Size: M = Medium (180px wide)
```

**Fallback Method (Title Search)**
```javascript
// When ISBN cover fails, search by title
fetch(`https://openlibrary.org/search.json?title=${title}&limit=1`)
  .then(response => response.json())
  .then(data => {
    if (data.docs[0]?.cover_i) {
      // Use cover ID
      img.src = `https://covers.openlibrary.org/b/id/${cover_i}-M.jpg`;
    }
  });
```

**Ultimate Fallback**
```
URL: https://images.unsplash.com/photo-1544947950-fa07a98d237f
Description: Generic book image placeholder
```

---

## 🔐 Security Considerations

| Concern | Mitigation |
|---------|------------|
| SQL Injection | SQLAlchemy ORM with parameterized queries |
| XSS | Jinja2 auto-escaping enabled by default |
| CSRF | Currently unprotected (add Flask-WTF for production) |
| Input Validation | HTML5 `required` attributes, server-side checks |

### Recommendations for Production

1. **Add CSRF Protection**
   ```python
   from flask_wtf.csrf import CSRFProtect
   csrf = CSRFProtect(app)
   ```

2. **Environment Variables**
   ```python
   app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY')
   ```

3. **Database Migrations**
   ```bash
   pip install flask-migrate
   flask db init
   flask db migrate
   flask db upgrade
   ```

---

## 📦 Dependencies

### Production Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| Flask | 3.0.0 | Web framework |
| Flask-SQLAlchemy | 3.1.1 | ORM integration |
| SQLAlchemy | 2.0.25 | Database toolkit |

### Dependency Graph
```
Flask 3.0.0
├── Werkzeug >= 3.0.0
├── Jinja2 >= 3.1.2
├── itsdangerous >= 2.1.2
├── click >= 8.1.3
└── blinker >= 1.6.2

Flask-SQLAlchemy 3.1.1
└── SQLAlchemy 2.0.25
    └── typing-extensions >= 4.2.0
```

---

## 🚀 Deployment Considerations

### Local Development
```bash
python main.py  # Debug mode enabled
```

### Production Deployment

1. **Use Production WSGI Server**
   ```bash
   pip install gunicorn
   gunicorn -w 4 main:app
   ```

2. **Environment Configuration**
   ```python
   app.config['DEBUG'] = False
   app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL')
   ```

3. **Static File Serving**
   - Use nginx or CDN for static assets
   - Enable gzip compression

4. **Database**
   - Consider PostgreSQL for production
   - Regular backups
   - Connection pooling

---

## 📊 Performance Optimizations

### Implemented
- [x] Lazy loading for book cover images (`loading="lazy"`)
- [x] CSS custom properties for theme switching (no re-render)
- [x] Minimal JavaScript (no frameworks)
- [x] Efficient SQLAlchemy queries

### Potential Improvements
- [ ] Image optimization and caching
- [ ] Service Worker for offline support
- [ ] Pagination for large libraries
- [ ] Database indexing on frequently queried columns

---

## 🧪 Testing Strategy

### Unit Tests (Recommended)
```python
def test_home_page(client):
    response = client.get('/')
    assert response.status_code == 200

def test_add_book(client):
    response = client.post('/add', data={
        'title': 'Test Book',
        'author': 'Test Author',
        'rating': 8.5
    })
    assert response.status_code == 302  # Redirect
```

### Integration Tests
- Database CRUD operations
- Form submission workflows
- API error handling

---

## 📈 Future Roadmap

### Phase 1: Enhanced Features
- [ ] Book notes and highlights
- [ ] Reading progress tracking
- [ ] Genre/category tags
- [ ] Search and filtering

### Phase 2: Social Features
- [ ] User authentication
- [ ] Public/private libraries
- [ ] Book recommendations
- [ ] Reading challenges

### Phase 3: Advanced
- [ ] Mobile app (PWA)
- [ ] Goodreads import
- [ ] Reading statistics
- [ ] AI-powered recommendations

---

<div align="center">

**Architecture designed for scalability and maintainability**

</div>
