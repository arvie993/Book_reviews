# 📚 Bookshelf

> A stunning, modern personal library application to curate, organize, and celebrate your reading journey.

<div align="center">

![Python](https://img.shields.io/badge/Python-3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-3.0-000000?style=for-the-badge&logo=flask&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)

**[Features](#-features) • [Demo](#-demo) • [Installation](#-installation) • [Usage](#-usage) • [Tech Stack](#-tech-stack) • [Contributing](#-contributing)**

</div>

---

## ✨ Features

### 📖 Library Management
- **Add Books** — Easily add books with title, author, ISBN, and personal rating
- **Edit Ratings** — Update your ratings as your perspective evolves
- **Remove Books** — Clean up your library when needed
- **Smart Book Covers** — Automatically fetches book covers via Open Library API using ISBN or title search

### 🎨 World-Class Design
- **Dark/Light Theme** — Beautiful themes with seamless toggle, persisted across sessions
- **Glassmorphism Effects** — Modern translucent UI with subtle gradients
- **Smooth Animations** — Elegant transitions and micro-interactions
- **Responsive Layout** — Looks stunning on any device from mobile to desktop
- **Floating Particles** — Ambient animated background for visual depth

### 📊 Library Statistics
- **Total Books Counter** — Track your collection size at a glance
- **Average Rating** — See your overall taste in literature
- **Unique Authors** — Discover how diverse your reading is

### 🔧 Technical Excellence
- **SQLite Database** — Reliable local data persistence
- **Flask Backend** — Lightweight, fast Python web framework
- **SQLAlchemy ORM** — Clean, Pythonic database operations
- **Open Library Integration** — Automatic book cover fetching

---

## 🎬 Demo

### Dark Theme
The default experience with deep blacks, purple accent gradients, and ambient lighting effects.

### Light Theme
A clean, minimal alternative perfect for daytime reading sessions.

### Book Cards
Each book displays:
- 📕 Book cover (auto-fetched or elegant placeholder)
- ⭐ Rating badge
- 📝 Title and author
- 🔧 Edit and delete actions

---

## 🚀 Installation

### Prerequisites
- Python 3.9 or higher
- pip (Python package manager)

### Quick Start

1. **Clone the repository**
   ```bash
   git clone https://github.com/arvie993/Book_reviews.git
   cd Book_reviews
   ```

2. **Create a virtual environment** (recommended)
   ```bash
   python -m venv venv
   
   # Windows
   venv\Scripts\activate
   
   # macOS/Linux
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Run the application**
   ```bash
   python main.py
   ```

5. **Open your browser**
   ```
   http://127.0.0.1:5000
   ```

---

## 📖 Usage

### Adding a Book
1. Click the **"Add New Book"** button
2. Enter the book title and author name
3. (Optional) Add the ISBN for automatic cover fetching
4. Slide the rating to your desired score
5. Click **"Add Book"**

### Editing a Rating
1. Find the book you want to update
2. Click the **"Edit"** button
3. Adjust the rating slider
4. Click **"Save Changes"**

### Removing a Book
1. Find the book you want to remove
2. Click the **"Remove"** button
3. Confirm the deletion

### Theme Toggle
- Click the 🌙/☀️ button in the top-right corner
- Your preference is saved automatically

---

## 🛠 Tech Stack

### Backend
| Technology | Purpose |
|------------|---------|
| **Flask 3.0** | Web framework |
| **SQLAlchemy 2.0** | ORM & database toolkit |
| **SQLite** | Database engine |

### Frontend
| Technology | Purpose |
|------------|---------|
| **HTML5** | Structure |
| **CSS3** | Styling with CSS custom properties |
| **Vanilla JavaScript** | Interactivity |
| **Inter & Newsreader** | Typography (Google Fonts) |

### Design Inspiration
- [Linear](https://linear.app) — Clean, focused interfaces
- [Notion](https://notion.so) — Elegant simplicity
- [Vercel](https://vercel.com) — Modern dark themes
- [Apple](https://apple.com) — Premium feel and animations

### APIs
- **Open Library Covers API** — Book cover images

---

## 📁 Project Structure

```
Book_reviews/
├── main.py                 # Flask application & routes
├── requirements.txt        # Python dependencies
├── README.md              # This file
├── ARCHITECTURE.md        # Technical architecture docs
├── instance/
│   └── new-books-collection.db  # SQLite database
├── static/
│   └── css/
│       └── style.css      # All styling
└── templates/
    ├── index.html         # Home page
    ├── add.html           # Add book form
    └── edit.html          # Edit rating form
```

---

## 🎨 Design System

### Color Palette
```css
/* Primary Colors */
--color-accent-primary: #6366f1    /* Indigo */
--color-accent-secondary: #8b5cf6  /* Purple */
--color-accent-tertiary: #a855f7   /* Violet */

/* Status Colors */
--color-success: #22c55e  /* Green */
--color-danger: #ef4444   /* Red */
--color-info: #3b82f6     /* Blue */
```

### Typography
- **Headings**: Newsreader (serif)
- **Body**: Inter (sans-serif)

---

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. **Fork** the repository
2. **Create** a feature branch (`git checkout -b feature/amazing-feature`)
3. **Commit** your changes (`git commit -m 'Add amazing feature'`)
4. **Push** to the branch (`git push origin feature/amazing-feature`)
5. **Open** a Pull Request

### Ideas for Contribution
- [ ] Reading progress tracking
- [ ] Book notes and highlights
- [ ] Genre/category tags
- [ ] Reading goals and statistics
- [ ] Export to CSV/JSON
- [ ] Book recommendations

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- [Open Library](https://openlibrary.org) for the fantastic book covers API
- [Google Fonts](https://fonts.google.com) for Inter and Newsreader typefaces
- [Unsplash](https://unsplash.com) for beautiful placeholder images
- The Flask and SQLAlchemy communities for excellent documentation

---

<div align="center">

**Built with ❤️ for book lovers everywhere**

[⬆ Back to Top](#-bookshelf)

</div>
