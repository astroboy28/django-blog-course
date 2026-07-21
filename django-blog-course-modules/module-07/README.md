# Module 07 — September 14 (6 hours)

**Part of:** ORM, QuerySet, Relations, Admin Interface

[⬅ Back to course overview](../README.md)

---

## Session 7 · September 14 (6 hours)

*This is a longer, 6-hour session. Plan for a 10-minute break roughly every hour.*

### Part A: Relationships between tables, explained with a diagram (30 minutes)

🔍 **WHAT THIS MEANS: Why do we need relationships?**

So far, `Post` is a totally standalone table. But real blogs have: one AUTHOR per post (we'll add this properly in Session 15, once we build logins), one CATEGORY per post (like "Tech" or "Travel"), and MULTIPLE TAGS per post (like `#django` AND `#tutorial` on the same post). These require two different kinds of relationships:

- **One-to-many** (ForeignKey): ONE category can have MANY posts, but each post has only ONE category. Think of it like ONE folder that can contain MANY files, but each file lives in only one folder.
- **Many-to-many**: ONE post can have MANY tags, AND one tag can apply to MANY different posts. Think of it like a shared Google Doc — many people can be added to many documents, with no single "owner" folder structure involved.

We'll draw this on the whiteboard as boxes and arrows before writing any code.

---

### Part B: Adding Category (a ForeignKey relationship) (90 minutes)

**Step 1 — Write the Category model**

Update `blog/models.py` — add a brand NEW class ABOVE `Post` (order matters here, since `Post` will refer to `Category`, so `Category` must be defined first in the file):

> 📄 **CODE** — `blog/models.py`
> ```python
> from django.db import models
> from django.utils.text import slugify
>
> class Category(models.Model):
>     name = models.CharField(max_length=100, unique=True)
>
>     def __str__(self):
>         return self.name
>
> class Post(models.Model):
>     STATUS_CHOICES = [("draft", "Draft"), ("published", "Published")]
>
>     title = models.CharField(max_length=200)
>     slug = models.SlugField(unique=True, blank=True)
>     content = models.TextField()
>     status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="published")
>     category = models.ForeignKey(
>         Category, on_delete=models.SET_NULL, null=True, blank=True, related_name="posts"
>     )
>     created_at = models.DateTimeField(auto_now_add=True)
>     updated_at = models.DateTimeField(auto_now=True)
>
>     def save(self, *args, **kwargs):
>         if not self.slug:
>             self.slug = slugify(self.title)
>         super().save(*args, **kwargs)
>
>     def __str__(self):
>         return self.title
> ```

🔍 **WHAT THIS MEANS, new lines only**

- `class Category(models.Model):` with just a `name` field — a very small, simple table. We're keeping it minimal on purpose: "Tech," "Travel," "Food," etc.
- `category = models.ForeignKey(Category, ...)` — this is THE line that creates the relationship. It tells Django "each `Post` row will store a reference (basically, an ID number) pointing to one row in the `Category` table."
- `on_delete=models.SET_NULL` — this answers the crucial question: "what happens to a Post if its Category gets deleted?" `SET_NULL` means "just clear the post's category back to empty/blank, don't delete the post itself." Other common options: `CASCADE` (delete the post too, if its category is deleted — dangerous, use carefully), `PROTECT` (refuse to let you delete a category at all if any posts still use it). We'll discuss when you'd choose each one.
- `null=True, blank=True` — because we chose `SET_NULL` above, the database column MUST be allowed to hold "no value" (`null=True` — this is a DATABASE-level rule). `blank=True` is the separate, FORM-level rule allowing a user to submit a post without picking any category at all.
- `related_name="posts"` — this names the REVERSE relationship. Without this, if you had a `Category` object, you'd have no easy built-in way to ask "which posts belong to this category?" With `related_name="posts"`, you can now write `some_category.posts.all()` — we'll try this out below.

**Step 2 — Register Category with the admin**

> 📄 **CODE** — `blog/admin.py`
> ```python
> from django.contrib import admin
> from .models import Post, Category
>
> @admin.register(Post)
> class PostAdmin(admin.ModelAdmin):
>     list_display = ("title", "status", "created_at")
>     list_filter = ("status",)
>     search_fields = ("title", "content")
>     prepopulated_fields = {"slug": ("title",)}
>
> @admin.register(Category)
> class CategoryAdmin(admin.ModelAdmin):
>     list_display = ("name",)
> ```

**Step 3 — Migrate**

> 💻 **TYPE THIS**
> ```
> python manage.py makemigrations
> python manage.py migrate
> ```

**Step 4 — Create categories and assign them, through the admin**

Go to `/admin/`, create 3 categories (e.g., "Tech," "Travel," "Food"), then edit a few of your existing posts to assign each one a category using the new dropdown that now appears on the post form.

**Step 5 — Practice querying across the relationship, in the shell**

> 💻 **TYPE THIS**
> ```
> python manage.py shell
> ```
> ```python
> from blog.models import Post, Category
>
> category = Category.objects.get(name="Tech")
> category.posts.all()                       # the reverse relation, thanks to related_name
>
> Post.objects.filter(category__name="Tech")  # same idea, starting from the Post side
>
> Post.objects.select_related("category")     # efficiently loads posts AND their category in one combined query
> ```

🔍 **WHAT THIS MEANS:** `category.posts.all()` and `Post.objects.filter(category__name="Tech")` return the same posts, just approached from opposite directions — one starts "from the category, give me its posts," the other starts "from all posts, filter down to ones in this category." `select_related("category")` is a performance optimization: normally, if you looped through 10 posts and accessed `.category.name` on each one, Django would run 11 separate SQL queries (1 for the posts, plus 1 more EACH time you touch `.category`) — this is called the "N+1 problem." `select_related` fetches everything in a single combined query instead. We'll SEE this difference visually using Debug Toolbar in Session 19.

---

### Part C: Break (15 minutes)

---

### Part D: Adding Tag (a many-to-many relationship) (90 minutes)

**Step 1 — Write the Tag model**

Add to `blog/models.py`:

> 📄 **CODE** — `blog/models.py` (add this class, and update Post)
> ```python
> class Tag(models.Model):
>     name = models.CharField(max_length=50, unique=True)
>
>     def __str__(self):
>         return self.name
>
> class Post(models.Model):
>     # ...existing fields stay the same...
>     tags = models.ManyToManyField(Tag, blank=True, related_name="posts")
>     # ...rest of the class stays the same...
> ```

🔍 **WHAT THIS MEANS:** `ManyToManyField` is different from `ForeignKey` in an important structural way: behind the scenes, Django secretly creates a THIRD, invisible table just to track which posts are linked to which tags (since neither the `Post` table nor the `Tag` table alone can hold "many-to-many" information — a single column can only point to ONE thing). You'll never have to manage that hidden table directly; Django handles it entirely for you. Also notice: many-to-many fields never need `on_delete`, because there's no "ownership" direction to worry about the way there was with ForeignKey.

**Step 2 — Migrate and register with admin**

> 💻 **TYPE THIS**
> ```
> python manage.py makemigrations
> python manage.py migrate
> ```

> 📄 **CODE** — `blog/admin.py`
> ```python
> from django.contrib import admin
> from .models import Post, Category, Tag
>
> @admin.register(Post)
> class PostAdmin(admin.ModelAdmin):
>     list_display = ("title", "status", "created_at")
>     list_filter = ("status",)
>     search_fields = ("title", "content")
>     prepopulated_fields = {"slug": ("title",)}
>     filter_horizontal = ("tags",)
>
> @admin.register(Category)
> class CategoryAdmin(admin.ModelAdmin):
>     list_display = ("name",)
>
> @admin.register(Tag)
> class TagAdmin(admin.ModelAdmin):
>     list_display = ("name",)
> ```

🔍 **WHAT THIS MEANS:** `filter_horizontal = ("tags",)` upgrades the plain, hard-to-use default multi-select box into a nicer two-column "available / chosen" widget with a search box, specifically for many-to-many fields in the admin.

**Step 3 — Create tags and assign them through the admin**

Create 4–5 tags (e.g., "django," "python," "beginner," "tutorial"). Edit a few posts and assign multiple tags to each one using the new widget.

**Step 4 — Practice in the shell**

> 💻 **TYPE THIS**
> ```python
> from blog.models import Post, Tag
>
> post = Post.objects.first()
> tag1 = Tag.objects.get(name="django")
> tag2 = Tag.objects.get(name="tutorial")
> post.tags.add(tag1, tag2)
> post.tags.all()
>
> Post.objects.filter(tags__name="django")
> Post.objects.prefetch_related("tags")   # efficient loading for many-to-many, similar idea to select_related
> ```

🔍 **WHAT THIS MEANS:** `post.tags.add(tag1, tag2)` links this post to both tags. Note we call `.add()` directly on `post.tags` — we do NOT reassign it with `=` the way we would a normal field, because `tags` isn't a simple column, it's a whole related-manager object with its own methods (`.add()`, `.remove()`, `.set()`, `.clear()`). `prefetch_related` is the many-to-many equivalent of `select_related` — same performance idea, different technique under the hood because many-to-many needs that hidden third table.

---

### Part E: Wrap-up and full-schema review (75 minutes)

**Whole-class review:** Draw the final schema together on the whiteboard: `Category (1) → (many) Post (many) ↔ (many) Tag`. Confirm every student can explain, in their own words, the difference between ForeignKey and ManyToManyField, and what `on_delete` controls.

**Independent practice (45 min):** Each student creates at least 8 total posts across the admin panel, with a mix of categories, tags, and statuses (some draft, some published) — this seeded data will be essential for testing pagination in Session 8, so don't skip this.

**End-of-session commit & push to GitHub:**

> 💻 **TYPE THIS** (in VS Code's integrated terminal — or use the Source Control panel, both explained in Session 1)
> ```
> git add .
> git commit -m "Add Category (ForeignKey) and Tag (ManyToMany) relations"
> git push
> ```

---

---
*Full code for this session is in [`solution/`](./solution/).*