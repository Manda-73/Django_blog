"""Full-text search for posts using Whoosh, with a database fallback.

The index lives in settings.SEARCH_INDEX_DIR. It is rebuilt from scratch by
`python manage.py create_search_index` and kept up to date automatically by
the signal handlers in blog/signals.py.
"""

import logging
import os

from django.conf import settings
from django.db.models import Q

from .models import Post

logger = logging.getLogger(__name__)

try:
    from whoosh import index
    from whoosh.fields import Schema, TEXT, ID, KEYWORD
    from whoosh.qparser import MultifieldParser, OrGroup

    WHOOSH_AVAILABLE = True
except ImportError:
    WHOOSH_AVAILABLE = False

SEARCH_FIELDS = ['title', 'content', 'excerpt', 'tags', 'category']
# Matches in the title or tags count for more than matches in the body.
FIELD_BOOSTS = {'title': 3.0, 'tags': 2.0, 'category': 1.5, 'excerpt': 1.2, 'content': 1.0}


def get_schema():
    return Schema(
        id=ID(stored=True, unique=True),
        title=TEXT(stored=True),
        content=TEXT,
        excerpt=TEXT,
        category=TEXT,
        tags=KEYWORD(commas=True, lowercase=True, scorable=True),
        author=TEXT,
    )


def _index_dir():
    return str(settings.SEARCH_INDEX_DIR)


def _post_document(post):
    return {
        'id': str(post.id),
        'title': post.title,
        'content': post.content,
        'excerpt': post.excerpt or '',
        'category': post.category.name if post.category else '',
        'tags': ','.join(tag.name for tag in post.tags.all()),
        'author': post.author.username,
    }


def _get_or_create_index():
    path = _index_dir()
    os.makedirs(path, exist_ok=True)
    if index.exists_in(path):
        return index.open_dir(path)
    return index.create_in(path, get_schema())


def create_search_index():
    """Rebuild the whole index from the published posts. Returns the count indexed."""
    if not WHOOSH_AVAILABLE:
        logger.warning("Whoosh not installed; search will use the database fallback")
        return 0

    path = _index_dir()
    os.makedirs(path, exist_ok=True)
    ix = index.create_in(path, get_schema())  # create_in wipes any existing index

    posts = (Post.objects.filter(status='published')
             .select_related('author', 'category')
             .prefetch_related('tags'))
    count = 0
    with ix.writer() as writer:
        for post in posts:
            writer.add_document(**_post_document(post))
            count += 1
    return count


def update_post_in_index(post):
    """Add or refresh one post; drafts are removed from the index."""
    if not WHOOSH_AVAILABLE:
        return
    try:
        ix = _get_or_create_index()
        with ix.writer() as writer:
            if post.status == 'published':
                writer.update_document(**_post_document(post))
            else:
                writer.delete_by_term('id', str(post.id))
    except Exception:
        logger.exception("Could not update search index for post %s", post.pk)


def remove_post_from_index(post_id):
    if not WHOOSH_AVAILABLE:
        return
    try:
        path = _index_dir()
        if index.exists_in(path):
            with index.open_dir(path).writer() as writer:
                writer.delete_by_term('id', str(post_id))
    except Exception:
        logger.exception("Could not remove post %s from search index", post_id)


def search_posts(query_string, limit=20):
    query_string = (query_string or '').strip()
    if not query_string:
        return []
    if WHOOSH_AVAILABLE and index.exists_in(_index_dir()):
        try:
            return whoosh_search(query_string, limit)
        except Exception:
            logger.exception("Whoosh search failed; falling back to database search")
    return database_search(query_string, limit)


def whoosh_search(query_string, limit=20):
    ix = index.open_dir(_index_dir())
    with ix.searcher() as searcher:
        parser = MultifieldParser(SEARCH_FIELDS, ix.schema, fieldboosts=FIELD_BOOSTS,
                                  group=OrGroup.factory(0.9))
        results = searcher.search(parser.parse(query_string), limit=limit)
        post_ids = [int(hit['id']) for hit in results]

    posts = (Post.objects.filter(id__in=post_ids, status='published')
             .select_related('author', 'category'))
    by_id = {post.id: post for post in posts}
    return [by_id[pid] for pid in post_ids if pid in by_id]  # keep relevance order


def database_search(query_string, limit=20):
    """Fallback: case-insensitive substring match on several fields."""
    search_query = Q()
    for term in query_string.split():
        search_query |= (
            Q(title__icontains=term)
            | Q(content__icontains=term)
            | Q(excerpt__icontains=term)
            | Q(category__name__icontains=term)
            | Q(tags__name__icontains=term)
        )
    return list(
        Post.objects.filter(search_query, status='published')
        .distinct()
        .select_related('author', 'category')[:limit]
    )
