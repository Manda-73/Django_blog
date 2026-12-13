"""Content-based post recommendations.

Every published post is turned into a TF-IDF vector (title, excerpt, content,
category and tags, with title and tags weighted higher), and posts are ranked
by cosine similarity to the one being read. The similarity matrix is cached
and invalidated whenever a post changes (see blog/signals.py). If scikit-learn
is missing, or a post has no similar content, simpler tag/category/popularity
matches fill the remaining slots.
"""

import logging
import re
import string

from django.core.cache import cache

from .models import Post

logger = logging.getLogger(__name__)

try:
    import numpy as np
    from sklearn.feature_extraction.text import TfidfVectorizer
    from sklearn.metrics.pairwise import cosine_similarity

    ML_AVAILABLE = True
except ImportError:
    ML_AVAILABLE = False

CACHE_KEY = 'posts_similarity_matrix'
CACHE_TIMEOUT = 60 * 60
MIN_SIMILARITY = 0.05  # below this, two posts aren't meaningfully related


def invalidate_recommendations():
    cache.delete(CACHE_KEY)


def clean_text(text):
    text = re.sub(r'<[^>]+>', ' ', text)  # strip HTML tags
    text = text.translate(str.maketrans(string.punctuation, ' ' * len(string.punctuation)))
    return ' '.join(text.lower().split())


def get_post_content(post):
    """Text used to describe a post. Title and tags are repeated to weight them higher."""
    tags = ' '.join(tag.name for tag in post.tags.all())
    category = post.category.name if post.category else ''
    parts = [
        post.title, post.title,
        tags, tags,
        category,
        post.excerpt or '',
        post.content,
    ]
    return ' '.join(p for p in parts if p)


def get_recommended_posts(current_post, num_recommendations=4):
    recommended = []
    if ML_AVAILABLE:
        try:
            recommended = get_ml_recommendations(current_post, num_recommendations)
        except Exception:
            logger.exception("ML recommendations failed; using simple recommendations")
            recommended = []

    if len(recommended) < num_recommendations:
        exclude_ids = {current_post.id, *(p.id for p in recommended)}
        recommended += get_simple_recommendations(
            current_post, num_recommendations - len(recommended), exclude_ids)
    return recommended


def calculate_similarity_matrix():
    posts = list(Post.objects.filter(status='published')
                 .select_related('category').prefetch_related('tags'))
    if len(posts) < 2:
        return None

    documents = [clean_text(get_post_content(post)) for post in posts]
    n_docs = len(documents)
    vectorizer = TfidfVectorizer(
        stop_words='english',
        ngram_range=(1, 1),  # single words; bigrams were too sparse for short posts
        sublinear_tf=True,
        max_features=5000,
        min_df=1,
        # Ignore words that appear in almost every post, once there are enough posts
        # for that to mean something.
        max_df=0.85 if n_docs >= 5 else 1.0,
    )
    try:
        tfidf_matrix = vectorizer.fit_transform(documents)
    except ValueError:  # e.g. every post contains only stop words
        return None

    data = {
        'similarity_matrix': cosine_similarity(tfidf_matrix),
        'post_ids': [post.id for post in posts],
    }
    cache.set(CACHE_KEY, data, CACHE_TIMEOUT)
    return data


def get_ml_recommendations(current_post, num_recommendations=4):
    data = cache.get(CACHE_KEY) or calculate_similarity_matrix()
    if not data or current_post.id not in data['post_ids']:
        return []

    post_ids = data['post_ids']
    scores = data['similarity_matrix'][post_ids.index(current_post.id)]

    ranked = [
        (post_ids[i], float(scores[i])) for i in np.argsort(scores)[::-1]
        if post_ids[i] != current_post.id and scores[i] >= MIN_SIMILARITY
    ][:num_recommendations]

    posts = (Post.objects.filter(id__in=[pid for pid, _ in ranked], status='published')
             .select_related('author', 'category'))
    by_id = {post.id: post for post in posts}
    recommended = []
    for pid, score in ranked:
        if pid in by_id:
            by_id[pid].similarity = score  # cosine similarity, 0..1, shown on the post page
            recommended.append(by_id[pid])
    return recommended


def get_simple_recommendations(current_post, num_recommendations=4, exclude_ids=None):
    """Posts sharing tags, then the same category, then the most viewed."""
    exclude_ids = set(exclude_ids or {current_post.id})
    recommended = []
    published = Post.objects.filter(status='published').select_related('author', 'category')

    candidates = []
    if current_post.tags.exists():
        candidates.append(published.filter(tags__in=current_post.tags.all()).distinct())
    if current_post.category_id:
        candidates.append(published.filter(category_id=current_post.category_id))
    candidates.append(published.order_by('-views', '-created_at'))

    for queryset in candidates:
        remaining = num_recommendations - len(recommended)
        if remaining <= 0:
            break
        for post in queryset.exclude(id__in=exclude_ids)[:remaining]:
            recommended.append(post)
            exclude_ids.add(post.id)
    return recommended
