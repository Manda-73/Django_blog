"""Sentence embeddings for posts.

Each published post is turned into a 384-number vector by a sentence-transformer
model. Posts about similar things get vectors pointing in similar directions,
even when they use different words ("car" vs "automobile"). The vectors are
stored in PostgreSQL (pgvector) and searched with an HNSW index; see
blog/recommendations.py.

The model is loaded lazily on first use and then kept in memory.
"""

import logging
import threading

from django.conf import settings

logger = logging.getLogger(__name__)

try:
    from sentence_transformers import SentenceTransformer

    EMBEDDINGS_AVAILABLE = True
except ImportError:
    EMBEDDINGS_AVAILABLE = False

_model = None
_model_lock = threading.Lock()


def get_model():
    global _model
    if _model is None:
        with _model_lock:
            if _model is None:
                _model = SentenceTransformer(settings.EMBEDDING_MODEL, device='cpu')
    return _model


def post_text(post):
    """The text that describes a post. Title, tags and category come first because
    the model only reads roughly the first 256 word pieces."""
    tags = ', '.join(tag.name for tag in post.tags.all())
    parts = [
        post.title,
        f'Tags: {tags}' if tags else '',
        f'Category: {post.category.name}' if post.category else '',
        post.excerpt or '',
        post.content,
    ]
    return '\n'.join(p for p in parts if p)


def embed_texts(texts):
    """Return one unit-length vector (numpy array) per text."""
    return get_model().encode(list(texts), normalize_embeddings=True,
                              convert_to_numpy=True, show_progress_bar=False)


def update_post_embedding(post):
    """Recompute and store one post's embedding without triggering save signals."""
    from .models import Post

    if not EMBEDDINGS_AVAILABLE:
        return
    try:
        vector = embed_texts([post_text(post)])[0]
        Post.objects.filter(pk=post.pk).update(embedding=vector)
        post.embedding = vector
    except Exception:
        logger.exception("Could not compute embedding for post %s", post.pk)


def embed_all_posts(batch_size=64):
    """(Re)compute embeddings for every post. Returns how many were embedded."""
    from .models import Post

    posts = list(Post.objects.select_related('category').prefetch_related('tags'))
    for start in range(0, len(posts), batch_size):
        batch = posts[start:start + batch_size]
        vectors = embed_texts(post_text(p) for p in batch)
        for post, vector in zip(batch, vectors):
            post.embedding = vector
        Post.objects.bulk_update(batch, ['embedding'])
    return len(posts)
