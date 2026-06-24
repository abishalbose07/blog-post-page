from django.db import models
from django.utils.text import slugify

class Post(models.Model):
    title = models.CharField(max_length=300)
    content = models.TextField()
    img_url = models.URLField(blank=True, null=True)
    slug = models.SlugField(unique=True)

    def save(self, *args, **kwargs):
        self.slug = slugify(self.title)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.title