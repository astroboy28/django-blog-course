# Module 13 — October 5 (3 hours)

**Part of:** Forms, ModelForms, Validation, Error Display

[⬅ Back to course overview](../README.md)

---

## Session 13 · October 5 (3 hours)

### Part A: Validating the uploaded image (60 minutes)

🔍 **WHAT THIS MEANS: Why validate images specifically?**

Right now, a user could upload a 50MB image (slowing down our whole site) or even rename a non-image file to end in `.jpg` and try to upload it. We add our OWN custom validation, using the same `clean_<fieldname>` pattern from Session 11.

**Step 1 — Add `clean_cover_image` to PostForm**

> 📄 **CODE** — `blog/forms.py` (add this method to `PostForm`)
> ```python
> def clean_cover_image(self):
>     image = self.cleaned_data.get("cover_image")
>     if image:
>         if image.size > 5 * 1024 * 1024:
>             raise forms.ValidationError("Image file too large ( max 5MB ).")
>         valid_extensions = [".jpg", ".jpeg", ".png", ".webp"]
>         if not any(image.name.lower().endswith(ext) for ext in valid_extensions):
>             raise forms.ValidationError("Unsupported file type. Use JPG, PNG, or WEBP.")
>     return image
> ```

🔍 **WHAT THIS MEANS, line by line**

- `image = self.cleaned_data.get("cover_image")` — we use `.get()` (not `[...]`) since this field is optional and might be `None`.
- `if image:` — only run our checks if a file was ACTUALLY uploaded (skip validation entirely for posts with no image, since that's allowed).
- `image.size > 5 * 1024 * 1024` — `.size` gives the file size in bytes. `1024 * 1024` = roughly one megabyte, so `5 * 1024 * 1024` = roughly 5 megabytes. We reject anything larger.
- `valid_extensions = [...]` and the `if not any(...)` line — checks the uploaded filename ends with one of our allowed extensions. `any(...)` returns `True` if AT LEAST ONE of the checks inside it is `True` — here, we check the filename against each allowed extension in turn.
- `return image` — as always, the cleaned value must be returned at the end.

**Step 2 — Test it**

Try uploading a `.pdf` or `.txt` file renamed with a fake `.jpg` extension — you should see your custom error message. (For genuinely testing the 5MB limit, find or create a large sample image online.)

---

### Part B: Automatically resizing images after upload (60 minutes)

🔍 **WHAT THIS MEANS: Why resize server-side?**

Even after our 5MB size-limit check, a user might upload a perfectly valid, oddly-shaped 4000×3000 pixel photo — much bigger than we actually need for a blog cover image, wasting storage space and slowing down page loads. We'll automatically shrink any oversized image right after it's saved.

**Step 1 — Update the model's `save()` method**

> 📄 **CODE** — `blog/models.py` (update the top imports and the `save` method)
> ```python
> from django.db import models
> from django.utils.text import slugify
> from PIL import Image
>
> class Post(models.Model):
>     # ...existing fields stay exactly the same...
>
>     def save(self, *args, **kwargs):
>         if not self.slug:
>             self.slug = slugify(self.title)
>         super().save(*args, **kwargs)
>         if self.cover_image:
>             img_path = self.cover_image.path
>             img = Image.open(img_path)
>             if img.height > 800 or img.width > 800:
>                 img.thumbnail((800, 800))
>                 img.save(img_path)
> ```

🔍 **WHAT THIS MEANS, line by line**

- `from PIL import Image` — imports Pillow's image-handling tool. (Fun fact: the library installs as `pillow` but the actual Python code you import is still named `PIL`, for historical reasons — a common point of confusion.)
- `super().save(*args, **kwargs)` — **notice this now happens FIRST**, before our resizing code. Why? Because the image file doesn't actually exist anywhere on disk yet until AFTER Django's normal save process writes it there. We physically can't resize a file that doesn't exist yet.
- `if self.cover_image:` — only try to resize if there IS an image (skip entirely for text-only posts).
- `img_path = self.cover_image.path` — `.path` gives the FULL FILE SYSTEM location (not the web URL — different from `.url`, which we used in templates) so Pillow can actually open the real file.
- `img = Image.open(img_path)` — opens the image file using Pillow.
- `if img.height > 800 or img.width > 800:` — only bother resizing if it's actually bigger than we need.
- `img.thumbnail((800, 800))` — Pillow's `.thumbnail()` method resizes the image to FIT WITHIN an 800×800 box, while automatically preserving its original aspect ratio (so images never look stretched or squished).
- `img.save(img_path)` — writes the resized image back to the SAME file location, overwriting the original oversized version.

**Step 2 — Test it**

Upload a large image (over 800px in either dimension) through the create-post form, then check the actual file in your `media/post_covers/` folder — either by opening it directly, or by right-clicking → Properties/Get Info to see its new dimensions. It should now be capped at 800px in its larger dimension.

---

### Part C: A nicer touch — instant image preview before uploading (40 minutes)

🔍 **WHAT THIS MEANS: Why JavaScript here?**

Everything so far has run on the SERVER (Python/Django) — the browser only sees the RESULT after a full page reload. A live image preview, shown the INSTANT a user picks a file (before even clicking Submit), needs to happen entirely in the BROWSER, which means we need a little bit of JavaScript — the one other major building block of the web, alongside HTML and CSS, that actually runs on the user's own computer rather than the server.

> 📄 **CODE** — addition to `blog/templates/blog/post_form.html`, right after the `{% for field in form %}...{% endfor %}` loop, still inside the `<form>` tag
> ```html
> <div class="mb-3">
>   <img id="preview" style="max-width:200px; display:none;" class="rounded">
> </div>
> <script>
>   const fileInput = document.querySelector('input[type="file"]');
>   if (fileInput) {
>     fileInput.addEventListener('change', function(event) {
>       const preview = document.getElementById('preview');
>       preview.src = URL.createObjectURL(event.target.files[0]);
>       preview.style.display = 'block';
>     });
>   }
> </script>
> ```

🔍 **WHAT THIS MEANS, briefly (full JavaScript teaching is outside this course's scope, but here's the gist):**

- `document.querySelector('input[type="file"]')` — finds our file-upload input element on the page.
- `.addEventListener('change', function(event) {...})` — says "whenever the user picks a different file, run this code."
- `URL.createObjectURL(event.target.files[0])` — creates a temporary, browser-only URL representing the file the user just picked, WITHOUT needing to upload it to the server first.
- We set that temporary URL as our `<img id="preview">` element's `src`, and un-hide it.

Test it: go to the create-post form, click "Choose File," pick an image — a small preview should instantly appear above the Save button, before you've even submitted anything.

---

### Part D: Full regression pass on the image pipeline (20 minutes)

Checklist, tested by every student:

- [ ] Create a post with a valid small image — works, displays correctly everywhere.
- [ ] Create a post with NO image — works, no broken image icon anywhere.
- [ ] Try uploading an oversized file (if you can find/create a 6MB+ image) — get the friendly size error.
- [ ] Try uploading a non-image file with a fake extension — get the friendly type error.
- [ ] Upload a large-dimension image — confirm it gets auto-resized on disk.
- [ ] Edit an EXISTING post and change its image — confirm the new one replaces the old one correctly on the detail page.

**End-of-session commit & push to GitHub:**

> 💻 **TYPE THIS** (in VS Code's integrated terminal — or use the Source Control panel, both explained in Session 1)
> ```
> git add .
> git commit -m "Validate and auto-resize uploaded images; add live preview"
> git push
> ```

---

---
*Full code for this session is in [`solution/`](./solution/).*