# Module 12 — September 28 (3 hours)

**Part of:** Forms, ModelForms, Validation, Error Display

[⬅ Back to course overview](../README.md)

---

## Session 12 · September 28 (3 hours)

### Part A: Adding an image field to Post (40 minutes)

🔍 **WHAT THIS MEANS: Pillow**

Remember we installed `pillow` all the way back in Session 1? Django's `ImageField` (which we're about to add) actually REQUIRES the Pillow library to be installed behind the scenes, even though we never call it directly ourselves — Django uses it internally to verify uploaded files are genuinely valid images.

**Step 1 — Add the field**

> 📄 **CODE** — `blog/models.py` (add this line inside the `Post` class, anywhere among the other fields)
> ```python
> cover_image = models.ImageField(upload_to="post_covers/", blank=True, null=True)
> ```

🔍 **WHAT THIS MEANS:**
- `models.ImageField(...)` — a special field type that stores an uploaded image. Behind the scenes, Django does NOT store the actual image data inside the PostgreSQL database itself — it saves the image as a regular file on your hard drive, and stores just the FILE PATH as text in the database column. This is standard practice — databases are bad at efficiently storing large binary files like images.
- `upload_to="post_covers/"` — a subfolder name where uploaded images will be organized (we'll configure exactly WHERE that subfolder physically lives in Part B).
- `blank=True, null=True` — makes the cover image fully optional, same reasoning as `category` back in Session 7.

**Step 2 — Migrate**

> 💻 **TYPE THIS**
> ```
> python manage.py makemigrations
> python manage.py migrate
> ```

---

### Part B: Configuring where uploaded files live (40 minutes)

🔍 **WHAT THIS MEANS: MEDIA_URL vs. STATIC_URL**

Back in Session 3, we set up `STATIC_URL`/`STATICFILES_DIRS` for files WE create ourselves as developers (our CSS). **Media files** are different — they're files UPLOADED BY USERS while the site is running (like blog cover photos). Django keeps these two concepts completely separate.

**Step 1 — Add media settings**

> 📄 **CODE** — `config/settings.py` (add near the STATIC settings)
> ```python
> MEDIA_URL = "/media/"
> MEDIA_ROOT = BASE_DIR / "media"
> ```

🔍 **WHAT THIS MEANS:** `MEDIA_ROOT` is the actual folder ON YOUR HARD DRIVE where uploaded files get physically saved (a new `media` folder inside your project, created automatically the first time someone uploads something). `MEDIA_URL` is the WEB ADDRESS PREFIX browsers will use to actually view those files.

**Step 2 — Serve media files during development**

> 📄 **CODE** — `config/urls.py`
> ```python
> from django.contrib import admin
> from django.urls import path, include
> from django.conf import settings
> from django.conf.urls.static import static
> import debug_toolbar
>
> urlpatterns = [
>     path("admin/", admin.site.urls),
>     path("", include("blog.urls")),
>     path("__debug__/", include(debug_toolbar.urls)),
> ]
>
> if settings.DEBUG:
>     urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
> ```

🔍 **WHAT THIS MEANS:** `if settings.DEBUG:` — this only applies while we're developing locally (`DEBUG = True`, which is Django's default until we change it in Session 20 for production). Normally, Django itself doesn't want to be responsible for serving raw media files in a real production website (a dedicated web server does that job better) — but for local development, this convenience line lets our own `runserver` handle it so we can see our uploads working right away.

---

### Part C: Updating the form and views for file uploads (60 minutes)

**Step 1 — Add `cover_image` to the form**

> 📄 **CODE** — `blog/forms.py` (update the `fields` list in `Meta`)
> ```python
> fields = ["title", "content", "category", "tags", "status", "cover_image"]
> ```

**Step 2 — Add `enctype` to the HTML form — THIS IS CRITICAL**

🔍 **WHAT THIS MEANS: enctype**

Normal HTML forms send data as plain text. Files (like images) are BINARY data, and need to be sent differently. `enctype="multipart/form-data"` tells the browser "package this submission specially, because it might contain files." **If you forget this one attribute, file uploads will silently fail** — the rest of the form will save fine, but the image will just never arrive. This trips up beginners (and even experienced developers who forget!) constantly.

> 📄 **CODE** — `blog/templates/blog/post_form.html` (update the opening `<form>` tag only)
> ```html
> <form method="post" enctype="multipart/form-data">
> ```

🔍 **WHAT THIS MEANS: Why don't we need to change our view code?**

You might expect we'd need to update `PostCreateView`/`PostUpdateView` in Python too — and if we were using a plain function-based view, we WOULD need to manually write `PostForm(request.POST, request.FILES)` (note the extra `request.FILES` — that's specifically where uploaded file data lives, separate from `request.POST`'s regular text data). But Django's CBVs (`CreateView`, `UpdateView`) automatically handle passing `request.FILES` into the form for us behind the scenes — this is one more thing CBVs quietly save us from writing by hand, on top of everything from Session 9.

**Step 3 — Display images in our templates**

> 📄 **CODE** — `blog/templates/blog/post_detail.html` (add near the top of the content block)
> ```html
> {% if post.cover_image %}
>   <img src="{{ post.cover_image.url }}" class="img-fluid rounded mb-3" alt="{{ post.title }}">
> {% endif %}
> ```

> 📄 **CODE** — `blog/templates/blog/post_list.html` (add inside each card, above the card-body div)
> ```html
> {% if post.cover_image %}
>   <img src="{{ post.cover_image.url }}" class="card-img-top" alt="{{ post.title }}">
> {% endif %}
> ```

🔍 **WHAT THIS MEANS:** `{% if post.cover_image %}` — since the image is optional, we always check it exists first, otherwise `{{ post.cover_image.url }}` would error out trying to build a URL for a file that was never uploaded. `.url` is a special property Django's `ImageField` provides automatically, giving us the correct web address (built from `MEDIA_URL`) to actually display the image in an `<img>` tag. `class="img-fluid"` is a Bootstrap class that makes images automatically resize to fit their container instead of overflowing.

✅ **CHECKPOINT:** Go to `/posts/new/`, fill out the form, and this time click "Choose File" and pick any image from your computer. Submit. Confirm the image appears on both the new post's detail page AND back on the homepage card. Then check your project folder on your hard drive — you should now see a real `media/post_covers/` folder containing the actual uploaded image file.

> ⚠️ **COMMON MISTAKES**
> - Image doesn't show, but no error either — 95% of the time this is the missing `enctype="multipart/form-data"` attribute. Double-check it's exactly right.
> - `ImportError` mentioning PIL/Pillow when running the server — Pillow isn't actually installed in your CURRENT virtual environment (maybe you're in a different terminal window without `(venv)` active). Reactivate your venv and run `pip install pillow` again to be sure.

**End-of-session commit & push to GitHub:**

> 💻 **TYPE THIS** (in VS Code's integrated terminal — or use the Source Control panel, both explained in Session 1)
> ```
> git add .
> git commit -m "Add cover image upload to posts"
> git push
> ```

---

---
*Full code for this session is in [`solution/`](./solution/).*