"""Keep the search index and post embeddings in sync with the posts."""

from django.db.models.signals import m2m_changed, post_delete, post_save
from django.dispatch import receiver

from .embeddings import update_post_embedding
from .models import Category, Post
from .search import remove_post_from_index, update_post_in_index

# Saving only these fields doesn't change a post's text.
NON_CONTENT_FIELDS = {'views', 'embedding'}


@receiver(post_save, sender=Post)
def post_saved(sender, instance, **kwargs):
    update_fields = kwargs.get('update_fields')
    if update_fields and set(update_fields) <= NON_CONTENT_FIELDS:
        return
    update_post_in_index(instance)
    update_post_embedding(instance)


@receiver(post_delete, sender=Post)
def post_deleted(sender, instance, **kwargs):
    remove_post_from_index(instance.pk)


@receiver(m2m_changed, sender=Post.tags.through)
def post_tags_changed(sender, instance, action, **kwargs):
    if action in ('post_add', 'post_remove', 'post_clear') and isinstance(instance, Post):
        update_post_in_index(instance)
        update_post_embedding(instance)


@receiver(post_save, sender=Category)
def category_saved(sender, instance, created, **kwargs):
    if not created:
        for post in instance.post_set.select_related('author', 'category'):
            update_post_in_index(post)
            update_post_embedding(post)
