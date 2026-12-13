from django.core.management.base import BaseCommand, CommandError

from blog.search import WHOOSH_AVAILABLE, create_search_index


class Command(BaseCommand):
    help = 'Rebuild the Whoosh full-text search index from all published posts'

    def handle(self, *args, **options):
        if not WHOOSH_AVAILABLE:
            raise CommandError('Whoosh is not installed (pip install -r requirements.txt)')
        count = create_search_index()
        self.stdout.write(self.style.SUCCESS(f'Indexed {count} published post(s)'))
