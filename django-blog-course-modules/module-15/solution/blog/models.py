from django.conf import settings

class Post(models.Model):
    # ...existing fields...
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="posts"
    )
    # ...rest of the class...
