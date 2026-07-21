def save(self, *args, **kwargs):
    if not self.slug:
        base_slug = slugify(self.title)
        slug = base_slug
        counter = 1
        while Post.objects.filter(slug=slug).exists():
            slug = f"{base_slug}-{counter}"
            counter += 1
        self.slug = slug
    super().save(*args, **kwargs)
    if self.cover_image:
        img_path = self.cover_image.path
        img = Image.open(img_path)
        if img.height > 800 or img.width > 800:
            img.thumbnail((800, 800))
            img.save(img_path)
