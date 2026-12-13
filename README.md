# BlogPlatform

A Django blogging site with user accounts, categories, tags, comments, full-text
search (Whoosh) and semantic post recommendations: sentence embeddings
(sentence-transformers) stored in PostgreSQL with pgvector and searched with an
HNSW nearest-neighbour index.

## Setup (Windows, local)

1. Install PostgreSQL 15+ and the [pgvector](https://github.com/pgvector/pgvector#windows)
   extension (on Windows: build it with the Visual Studio C++ Build Tools and
   `nmake /F Makefile.win install`), then create a database:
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
   python manage.py seed_demo        # 39 sample posts + search index + embeddings
   ```
5. Run it: `python manage.py runserver`, then open http://127.0.0.1:8000/ (admin at /admin/).

## Useful commands

| Command | What it does |
|---|---|
| `python manage.py test` | Run the test suite |
| `python manage.py create_search_index` | Rebuild the search index from scratch (it also updates itself automatically when posts change) |
| `python manage.py embed_posts` | Recompute every post's embedding (they also update automatically when posts change) |
| `python manage.py seed_demo` | Add sample posts (safe to run again) |

## How it works

- `blog/search.py`: Whoosh index over title, content, excerpt, tags and category, with title and
  tag matches ranked higher. Kept in sync by signal handlers in `blog/signals.py`; falls back
  to a database query if the index is missing.
- `blog/embeddings.py`: turns each post (title, tags, category, excerpt, content) into a
  384-dimension vector with the `all-MiniLM-L6-v2` sentence-transformer model. Recomputed
  automatically by signal handlers when a post, its tags or its category change. The model
  is downloaded on first use.
- `blog/recommendations.py`: finds the k nearest posts by cosine distance in PostgreSQL
  (`ORDER BY embedding <=> :vector LIMIT k`), served by an HNSW index from pgvector. Posts
  sharing tags or the category fill any remaining slots.
