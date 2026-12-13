"""Load sample categories, tags, posts and comments for demos.

Usage: python manage.py seed_demo
Safe to run more than once: existing posts (matched by slug) are left alone.
"""

from django.contrib.auth.models import User
from django.core.management import call_command
from django.core.management.base import BaseCommand
from django.db import transaction
from django.utils.text import slugify

from blog.demo_data import CATEGORIES, POSTS
from blog.models import Category, Comment, Post, Tag

COMMENTS = [
    'Really clear explanation, thanks!',
    'This helped me understand the concept much better.',
    'Could you write a follow-up with more examples?',
]


class Command(BaseCommand):
    help = 'Create sample categories, tags, posts and comments for demos'

    @transaction.atomic
    def handle(self, *args, **options):
        author, created = User.objects.get_or_create(username='demo_author')
        if created:
            author.set_unusable_password()
            author.save()
        reader, created = User.objects.get_or_create(username='demo_reader')
        if created:
            reader.set_unusable_password()
            reader.save()

        categories = {
            name: Category.objects.get_or_create(name=name, defaults={'description': desc})[0]
            for name, desc in CATEGORIES.items()
        }

        created_count = 0
        for i, (title, category, tags, excerpt, content) in enumerate(POSTS):
            slug = slugify(title)
            if Post.objects.filter(slug=slug).exists():
                continue
            post = Post.objects.create(
                title=title, slug=slug, author=author, category=categories[category],
                excerpt=excerpt, content=content, status='published', views=(len(POSTS) - i) * 7,
            )
            post.tags.set([Tag.objects.get_or_create(name=t)[0] for t in tags])
            Comment.objects.create(post=post, author=reader, content=COMMENTS[i % len(COMMENTS)])
            created_count += 1

        self.stdout.write(self.style.SUCCESS(f'Created {created_count} sample post(s)'))
        call_command('create_search_index', stdout=self.stdout)
        call_command('embed_posts', stdout=self.stdout)
