import pgvector.django
from django.db import migrations
from pgvector.django import VectorExtension


class Migration(migrations.Migration):

    dependencies = [
        ('blog', '0001_initial'),
    ]

    operations = [
        VectorExtension(),  # CREATE EXTENSION IF NOT EXISTS vector
        migrations.AddField(
            model_name='post',
            name='embedding',
            field=pgvector.django.VectorField(blank=True, dimensions=384, editable=False, null=True),
        ),
        migrations.AddIndex(
            model_name='post',
            index=pgvector.django.HnswIndex(ef_construction=64, fields=['embedding'], m=16,
                                            name='post_embedding_hnsw', opclasses=['vector_cosine_ops']),
        ),
    ]
