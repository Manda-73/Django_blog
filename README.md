# BlogPlatform

A Django blogging site with user accounts, categories, tags, comments, full-text
search (Whoosh) and content-based post recommendations (TF-IDF + cosine similarity,
scikit-learn). Data is stored in PostgreSQL.

## Setup (Windows, local)

1. Install PostgreSQL and create a database:
   ```
   "C:\Program Files\PostgreSQL\17\bin\createdb.exe" -U postgres blog_db
   ```
2. Create a virtualenv and install the dependencies:
   ```
   python -m venv .venv
   .venv\Scripts\activate
   pip install -r requirements.txt
   ```
3. Copy `.env.example` to `.env` and set `DB_PASSWORD` (and the other values if yours differ).
4. Create the tables, an admin user, and optional demo content:
   ```
   python manage.py migrate
   python manage.py createsuperuser
   python manage.py seed_demo        # 39 sample posts + builds the search index
   ```
5. Run it: `python manage.py runserver`, then open http://127.0.0.1:8000/ (admin at /admin/).

## Useful commands

| Command | What it does |
|---|---|
| `python manage.py test` | Run the test suite |
| `python manage.py create_search_index` | Rebuild the search index from scratch (it also updates itself automatically when posts change) |
| `python manage.py seed_demo` | Add sample posts (safe to run again) |

## How it works

- `blog/search.py`: Whoosh index over title, content, excerpt, tags and category, with title and
  tag matches ranked higher. Kept in sync by signal handlers in `blog/signals.py`; falls back
  to a database query if the index is missing.
- `blog/recommendations.py`: builds TF-IDF vectors for all published posts, ranks them by cosine
  similarity, caches the matrix, and invalidates it when posts change. Tops up with posts sharing
  tags or category when there aren't enough similar ones.
