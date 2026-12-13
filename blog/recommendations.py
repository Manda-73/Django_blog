"""Related-post recommendations using embeddings and pgvector.

Every post has a sentence embedding (see blog/embeddings.py) stored in a
pgvector column with an HNSW index. To recommend posts, PostgreSQL finds the
k nearest neighbours of the current post's vector by cosine distance:

    SELECT ... ORDER BY embedding <=> current_embedding LIMIT k

Cosine similarity = 1 - cosine distance; it's shown on the post page as "% match".
If a post has no embedding yet, or there aren't enough similar posts, posts
sharing tags or the category fill the remaining slots.
"""

from pgvector.django import CosineDistance

from .models import Post

MIN_SIMILARITY = 0.25  # below this, two posts aren't meaningfully related


def get_recommended_posts(current_post, num_recommendations=4):
    recommended = get_embedding_recommendations(current_post, num_recommendations)
    if len(recommended) < num_recommendations:
        exclude_ids = {current_post.id, *(p.id for p in recommended)}
        recommended += get_simple_recommendations(
            current_post, num_recommendations - len(recommended), exclude_ids)
    return recommended


def get_embedding_recommendations(current_post, num_recommendations=4):
    if current_post.embedding is None:
        return []

    nearest = (
        Post.objects.filter(status='published', embedding__isnull=False)
        .exclude(pk=current_post.pk)
        .annotate(distance=CosineDistance('embedding', current_post.embedding))
        .order_by('distance')  # served by the HNSW index on large tables
        .select_related('author', 'category')[:num_recommendations]
    )

    recommended = []
    for post in nearest:
        post.similarity = 1 - post.distance
        if post.similarity >= MIN_SIMILARITY:
            recommended.append(post)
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
