from django import forms
from django.utils.text import slugify
from .models import Post, Comment, Tag


class PostForm(forms.ModelForm):
    tags = forms.CharField(
        max_length=200,
        required=False,
        help_text="Enter tags separated by commas",
        widget=forms.TextInput(attrs={'placeholder': 'tag1, tag2, tag3'})
    )

    class Meta:
        model = Post
        fields = ['title', 'content', 'excerpt', 'category', 'tags', 'status', 'featured_image']
        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),
            'content': forms.Textarea(attrs={'class': 'form-control', 'rows': 15}),
            'excerpt': forms.Textarea(attrs={'class': 'form-control', 'rows': 3}),
            'category': forms.Select(attrs={'class': 'form-control'}),
            'status': forms.Select(attrs={'class': 'form-control'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance.pk:
            tags = ', '.join([tag.name for tag in self.instance.tags.all()])
            self.fields['tags'].initial = tags

    def _unique_slug(self, title):
        base = slugify(title)[:180] or 'post'
        slug, n = base, 2
        while Post.objects.filter(slug=slug).exclude(pk=self.instance.pk).exists():
            slug = f'{base}-{n}'
            n += 1
        return slug

    def save(self, commit=True):
        instance = super().save(commit=False)
        # The slug is set once, so editing a title doesn't break existing links.
        if not instance.slug:
            instance.slug = self._unique_slug(instance.title)

        if commit:
            instance.save()

            tags_input = self.cleaned_data.get('tags', '')
            if tags_input:
                tag_names = [tag.strip() for tag in tags_input.split(',') if tag.strip()]
                tags = []
                for tag_name in tag_names:
                    tag, created = Tag.objects.get_or_create(name=tag_name.lower())
                    tags.append(tag)
                instance.tags.set(tags)
            else:
                instance.tags.clear()

        return instance


class CommentForm(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ['content']
        widgets = {
            'content': forms.Textarea(attrs={
                'class': 'form-control',
                'rows': 4,
                'placeholder': 'Write your comment here...'
            }),
        }