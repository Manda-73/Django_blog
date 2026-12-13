import shutil
import tempfile
from pathlib import Path

from django.contrib.auth.models import User
from django.core.cache import cache
from django.test import TestCase, override_settings
from django.urls import reverse

from .models import Category, Comment, Post, Tag
from .recommendations import get_recommended_posts
from .search import create_search_index, search_posts


class BlogTestCase(TestCase):
    """Each test gets its own empty search index directory and a clean cache."""

    def setUp(self):
        self.index_dir = tempfile.mkdtemp()
        override = override_settings(SEARCH_INDEX_DIR=Path(self.index_dir))
        override.enable()
        self.addCleanup(override.disable)
        self.addCleanup(shutil.rmtree, self.index_dir, ignore_errors=True)
        cache.clear()

        self.user = User.objects.create_user('alice', password='S3cure-pass-123')
        self.other = User.objects.create_user('bob', password='S3cure-pass-123')
        self.ml = Category.objects.create(name='Machine Learning')
        self.web = Category.objects.create(name='Web')

    def make_post(self, title, content, category=None, tags=(), status='published', author=None):
        post = Post.objects.create(
            title=title, slug=title.lower().replace(' ', '-'), content=content,
            category=category, status=status, author=author or self.user)
        post.tags.set([Tag.objects.get_or_create(name=t)[0] for t in tags])
        return post


class PostViewTests(BlogTestCase):
    def test_home_lists_only_published_posts(self):
        self.make_post('Visible', 'text')
        self.make_post('Hidden', 'text', status='draft')
        response = self.client.get(reverse('blog:home'))
        self.assertContains(response, 'Visible')
        self.assertNotContains(response, 'Hidden')

    def test_detail_increments_views(self):
        post = self.make_post('Counted', 'text')
        self.client.get(post.get_absolute_url())
        self.client.get(post.get_absolute_url())
        post.refresh_from_db()
        self.assertEqual(post.views, 2)

    def test_create_requires_login(self):
        response = self.client.get(reverse('blog:post_create'))
        self.assertEqual(response.status_code, 302)

    def test_create_post_with_tags(self):
        self.client.login(username='alice', password='S3cure-pass-123')
        response = self.client.post(reverse('blog:post_create'), {
            'title': 'My New Post', 'content': 'Body', 'excerpt': '',
            'category': self.web.pk, 'tags': 'Django, python , ', 'status': 'published',
        })
        post = Post.objects.get(title='My New Post')
        self.assertRedirects(response, post.get_absolute_url())
        self.assertEqual(post.author, self.user)
        self.assertEqual(post.slug, 'my-new-post')
        self.assertEqual(sorted(t.name for t in post.tags.all()), ['django', 'python'])
        self.assertIsNotNone(post.published_at)

    def test_duplicate_titles_get_unique_slugs(self):
        self.client.login(username='alice', password='S3cure-pass-123')
        data = {'title': 'Same', 'content': 'x', 'excerpt': '', 'category': self.web.pk,
                'tags': '', 'status': 'published'}
        self.client.post(reverse('blog:post_create'), data)
        self.client.post(reverse('blog:post_create'), data)
        self.assertEqual(sorted(Post.objects.values_list('slug', flat=True)), ['same', 'same-2'])

    def test_editing_title_keeps_slug(self):
        post = self.make_post('Original', 'x', category=self.web)
        self.client.login(username='alice', password='S3cure-pass-123')
        self.client.post(reverse('blog:post_update', args=[post.slug]), {
            'title': 'Renamed', 'content': 'x', 'excerpt': '', 'category': self.web.pk,
            'tags': '', 'status': 'published'})
        post.refresh_from_db()
        self.assertEqual((post.title, post.slug), ('Renamed', 'original'))

    def test_cannot_edit_someone_elses_post(self):
        post = self.make_post('Alices', 'x')
        self.client.login(username='bob', password='S3cure-pass-123')
        response = self.client.get(reverse('blog:post_update', args=[post.slug]))
        self.assertEqual(response.status_code, 404)

    def test_add_comment(self):
        post = self.make_post('Commented', 'x')
        self.client.login(username='bob', password='S3cure-pass-123')
        self.client.post(reverse('blog:add_comment', args=[post.slug]), {'content': 'Nice!'})
        self.assertTrue(Comment.objects.filter(post=post, author=self.other, content='Nice!').exists())
        self.assertContains(self.client.get(post.get_absolute_url()), 'Nice!')


class SearchTests(BlogTestCase):
    def test_index_tracks_saves_and_deletes(self):
        create_search_index()
        post = self.make_post('Whoosh Indexing', 'full text search engines', tags=['search'])
        self.assertEqual(search_posts('engines'), [post])
        self.assertEqual(search_posts('search'), [post])  # found by tag

        post.status = 'draft'
        post.save()
        self.assertEqual(search_posts('engines'), [])

        post.status = 'published'
        post.save()
        post.delete()
        self.assertEqual(search_posts('engines'), [])

    def test_rebuild_does_not_duplicate(self):
        post = self.make_post('Unique', 'zebra')
        create_search_index()
        create_search_index()
        self.assertEqual(search_posts('zebra'), [post])

    def test_title_matches_rank_first(self):
        body = self.make_post('Cooking', 'a short note about python snakes')
        title = self.make_post('Python Basics', 'variables and loops')
        create_search_index()
        self.assertEqual(search_posts('python'), [title, body])


class RecommendationTests(BlogTestCase):
    def test_recommends_most_similar_content(self):
        tfidf = self.make_post('TF-IDF vectors', 'tfidf vectors cosine similarity text documents',
                               category=self.ml)
        cosine = self.make_post('Cosine similarity', 'cosine similarity between text vectors',
                                category=self.ml)
        self.make_post('Bootstrap grid', 'responsive css layout columns', category=self.web)
        recs = get_recommended_posts(tfidf, num_recommendations=1)
        self.assertEqual(recs, [cosine])

    def test_never_recommends_itself_or_drafts(self):
        post = self.make_post('Main', 'alpha beta gamma')
        self.make_post('Draft', 'alpha beta gamma', status='draft')
        other = self.make_post('Other', 'delta epsilon')
        self.assertEqual(get_recommended_posts(post), [other])

    def test_new_post_invalidates_cache(self):
        first = self.make_post('Neural networks', 'deep learning neural networks training')
        self.make_post('Gardening', 'plants soil water sunlight')
        get_recommended_posts(first)  # fills the cache
        similar = self.make_post('Training networks', 'neural networks deep learning layers')
        self.assertEqual(get_recommended_posts(first, num_recommendations=1), [similar])
