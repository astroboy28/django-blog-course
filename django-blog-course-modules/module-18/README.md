# Module 18 — October 16 (3 hours)

**Part of:** Screen Consolidation, Bug Fixes, UI Improvements, Presentations & Reviews

[⬅ Back to course overview](../README.md)

---

## Session 18 · October 16 (3 hours)

### Part A: Fixing slug collisions (45 minutes)

🔍 **WHAT THIS MEANS: The bug**

Recall Session 5: our `save()` method generates a slug from the title using `slugify()`. But `slug` also has `unique=True` (also from Session 5) — so what happens if TWO different posts both have the title "Hello World"? Test it yourself first: try creating two posts with the exact same title, and watch it crash with a database `IntegrityError`. This is a real bug we need to fix.

**Step 1 — Fix it in `models.py`**

> 📄 **CODE** — `blog/models.py` (replace the `save` method)
> ```python
> def save(self, *args, **kwargs):
>     if not self.slug:
>         base_slug = slugify(self.title)
>         slug = base_slug
>         counter = 1
>         while Post.objects.filter(slug=slug).exists():
>             slug = f"{base_slug}-{counter}"
>             counter += 1
>         self.slug = slug
>     super().save(*args, **kwargs)
>     if self.cover_image:
>         img_path = self.cover_image.path
>         img = Image.open(img_path)
>         if img.height > 800 or img.width > 800:
>             img.thumbnail((800, 800))
>             img.save(img_path)
> ```

🔍 **WHAT THIS MEANS, the new logic**

- `base_slug = slugify(self.title)` — the "ideal" slug, same as before.
- `slug = base_slug` then `counter = 1` — we start by trying the ideal slug as-is.
- `while Post.objects.filter(slug=slug).exists():` — 🔍 **WHAT THIS MEANS: `while` loop.** Unlike a `for` loop (which repeats a FIXED number of times), a `while` loop keeps repeating AS LONG AS its condition stays true. Here: "keep checking, for as long as a post with this exact slug already exists somewhere in the database."
- `slug = f"{base_slug}-{counter}"` — if the ideal slug is already taken, try appending a number, like `hello-world-1`.
- `counter += 1` — increment the number, so if `hello-world-1` is ALSO somehow taken, the next attempt becomes `hello-world-2`, and so on, until we find one that's free.
- `self.slug = slug` — once the loop finishes (meaning we found a genuinely unique slug), assign it.

Test it: create two posts both titled "Hello World" again — this time it should succeed, with slugs `hello-world` and `hello-world-1`.

---

### Part B: Fixing orphaned media files (60 minutes)

🔍 **WHAT THIS MEANS: The bug**

Delete a post that has a cover image (try it now) — the database ROW disappears correctly, but go check your `media/post_covers/` folder on your hard drive: the actual image FILE is still sitting there, permanently, taking up space forever, with nothing pointing to it anymore. This is called an "orphaned file," and over time, on a real production site, this quietly wastes storage.

**Step 1 — Introduce Django signals**

🔍 **WHAT THIS MEANS: Signals**

A **signal** lets you say "whenever event X happens ANYWHERE in the app, automatically also run this other piece of code" — without having to manually remember to call that code every single place the event could occur. We want "whenever a `Post` gets deleted, ALSO delete its image file" to happen automatically and reliably, no matter HOW the post got deleted (through our website, through the admin panel, through the Django shell — signals catch all of these).

**Step 2 — Write the signal**

Create a new file: `blog/signals.py`

> 📄 **CODE** — `blog/signals.py`
> ```python
> import os
> from django.db.models.signals import post_delete
> from django.dispatch import receiver
> from .models import Post
>
> @receiver(post_delete, sender=Post)
> def delete_post_image(sender, instance, **kwargs):
>     if instance.cover_image and os.path.isfile(instance.cover_image.path):
>         os.remove(instance.cover_image.path)
> ```

🔍 **WHAT THIS MEANS, line by line**

- `import os` — Python's built-in toolkit for interacting with the operating system/file system directly (checking if files exist, deleting them, etc).
- `from django.db.models.signals import post_delete` — imports the specific signal we care about: "a delete just happened."
- `from django.dispatch import receiver` — the decorator tool used to "listen" for a signal.
- `@receiver(post_delete, sender=Post)` — "run the function below, automatically, every time a `post_delete` signal fires, specifically for the `Post` model" (`sender=Post` narrows it — without this, it would trigger for EVERY model's deletions across the whole project).
- `def delete_post_image(sender, instance, **kwargs):` — signal handler functions have a required specific shape: `sender` (which model class triggered it), `instance` (the actual object instance that was just deleted), and `**kwargs` (catches any other extra information Django's signal system might pass along that we don't need to use by name).
- `if instance.cover_image and os.path.isfile(instance.cover_image.path):` — safety checks: does this deleted post even HAVE an image, and does that file ACTUALLY still exist on disk (avoiding a crash if it was somehow already removed).
- `os.remove(instance.cover_image.path)` — actually deletes the file from the hard drive.

**Step 3 — Make sure Django actually loads this file**

Signal files aren't automatically discovered just by existing — we need to explicitly import it when the app starts up.

> 📄 **CODE** — `blog/apps.py` (Django already created this file back in Session 1; update it)
> ```python
> from django.apps import AppConfig
>
> class BlogConfig(AppConfig):
>     default_auto_field = "django.db.models.BigAutoField"
>     name = "blog"
>
>     def ready(self):
>         import blog.signals
> ```

🔍 **WHAT THIS MEANS:** `def ready(self):` is a special method Django automatically calls once, when the app is fully loaded and ready to go — a safe, standard place to "hook up" signal listeners.

**Step 4 — Test it**

Create a post with an image, note the exact filename in `media/post_covers/`, delete the post through the website, then check that folder again — the file should now genuinely be gone.

---

### Part C: Fixing pagination + filters losing each other (45 minutes)

🔍 **WHAT THIS MEANS: The bug** *(This anticipates a feature we'll fully build in Session 19 — for now, we fix the underlying pattern so it's ready.)*

When a page has BOTH filtering (like "show only Tech posts") AND pagination, clicking "Next Page" using our current `_pagination.html` partial would lose the filter, silently showing ALL posts again instead of staying within the filtered category. Let's fix the pagination partial now, proactively, so it's correct before we add filtering next session.

> 📄 **CODE** — `blog/templates/blog/partials/_pagination.html` (updated)
> ```html
> {% if page_obj.has_other_pages %}
> <nav>
>   <ul class="pagination justify-content-center">
>     {% if page_obj.has_previous %}
>       <li class="page-item"><a class="page-link" href="?page={{ page_obj.previous_page_number }}{% if request.GET.category %}&category={{ request.GET.category }}{% endif %}{% if request.GET.q %}&q={{ request.GET.q }}{% endif %}">Previous</a></li>
>     {% endif %}
>     <li class="page-item disabled"><span class="page-link">Page {{ page_obj.number }} of {{ page_obj.paginator.num_pages }}</span></li>
>     {% if page_obj.has_next %}
>       <li class="page-item"><a class="page-link" href="?page={{ page_obj.next_page_number }}{% if request.GET.category %}&category={{ request.GET.category }}{% endif %}{% if request.GET.q %}&q={{ request.GET.q }}{% endif %}">Next</a></li>
>     {% endif %}
>   </ul>
> </nav>
> {% endif %}
> ```

🔍 **WHAT THIS MEANS:** `{% if request.GET.category %}&category={{ request.GET.category }}{% endif %}` — checks if a `category` query parameter is CURRENTLY present in the URL, and if so, appends it onto the pagination link too, so it carries forward to the next/previous page. We're preparing for both `category` and `q` (search) parameters, which we'll actually start USING in Session 19.

---

### Part D: Empty-state and small copy polish (30 minutes)

Quick pass, as a class: confirm every list-type page (`post_list.html`, `my_posts.html`) has a friendly, helpful empty-state message (we already fixed this in Session 17's Part C, so this is mostly a verification + any final wording tweaks students want to make).

**End-of-session commit & push to GitHub:**

> 💻 **TYPE THIS** (in VS Code's integrated terminal — or use the Source Control panel, both explained in Session 1)
> ```
> git add .
> git commit -m "Fix slug collisions, orphaned media files, and pagination+filter interaction"
> git push
> ```

---

---
*Full code for this session is in [`solution/`](./solution/).*