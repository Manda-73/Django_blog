from django.core.management.base import BaseCommand, CommandError

from blog.embeddings import EMBEDDINGS_AVAILABLE, embed_all_posts


class Command(BaseCommand):
    help = 'Compute sentence embeddings for every post (used for recommendations)'

    def handle(self, *args, **options):
        if not EMBEDDINGS_AVAILABLE:
            raise CommandError('sentence-transformers is not installed (pip install -r requirements.txt)')
        count = embed_all_posts()
        self.stdout.write(self.style.SUCCESS(f'Embedded {count} post(s)'))
