# Module 10 — September 17 (6 hours)

**Part of:** List View, Detail View, Create, Edit, Delete, Class-Based Views

[⬅ Back to course overview](../README.md)

---

## Session 10 · September 17 (6 hours)

*6-hour session — plan hourly breaks.*

### Part A: The Create view (90 minutes)

🔍 **WHAT THIS MEANS: The "write" half of CRUD**

**CRUD** stands for **Create, Read, Update, Delete** — the four basic operations almost every data-driven app needs. We've built "Read" (list + detail). Today we build the other three. IMPORTANT NOTE FOR TODAY: we are NOT yet restricting who can create/edit/delete posts — literally anyone visiting our site could do this right now. That's intentional for today's lesson (we want to focus purely on the CRUD mechanics), and we will lock it down properly with logins in Session 15 — the instructor will remind you of this at the end of the session so nobody worries it was forgotten.

**Step 1 — Write the CreateView**

> 📄 **CODE** — `blog/views.py` (add these imports and this class)
> ```python
> from django.views.generic.edit import CreateView
> from django.urls import reverse_lazy
>
> class PostCreateView(CreateView):
>     model = Post
>     fields = ["title", "content", "category", "tags", "status"]
>     template_name = "blog/post_form.html"
>
>     def get_success_url(self):
>         return reverse_lazy("post_detail", kwargs={"slug": self.object.slug})
> ```

🔍 **WHAT THIS MEANS, line by line**

- `from django.views.generic.edit import CreateView` — this generic CBV handles "show a form, and when submitted, save a new object" for us.
- `fields = ["title", "content", "category", "tags", "status"]` — tells `CreateView` which Model fields to turn into form inputs, automatically. Notice we DON'T include `slug` here — since our `save()` method auto-generates it, we don't want the user typing it manually. We also don't include `created_at`/`updated_at` since those fill themselves in automatically too.
- `template_name = "blog/post_form.html"` — the template we're about to build.
- `def get_success_url(self):` — after a successful form submission, Django needs to know WHERE to redirect the user next (remember status code 302 from Session 1 — that's exactly what happens here).
- `self.object` — after `CreateView` successfully saves the new post, it stores that saved post as `self.object`, so we can refer to it — here, to grab its (newly auto-generated) slug for building the redirect URL.
- `reverse_lazy("post_detail", kwargs={"slug": self.object.slug})` — this is the Python-code equivalent of the `{% url %}` template tag we've used all along — it builds an actual URL string, given a URL name and any needed arguments. We use `reverse_lazy` (rather than `reverse`) specifically here because this code runs when the CLASS is first being defined, before any actual request has come in — `_lazy` versions wait to actually calculate the URL until it's really needed.

**Step 2 — Build the form template**

> 📄 **CODE** — `blog/templates/blog/post_form.html`
> ```html
> {% extends "blog/base.html" %}
> {% block title %}{% if object %}Edit Post{% else %}New Post{% endif %}{% endblock %}
> {% block content %}
> <h1>{% if object %}Edit Post{% else %}New Post{% endif %}</h1>
> <form method="post">
>   {% csrf_token %}
>   {{ form.as_p }}
>   <button type="submit" class="btn btn-success">Save</button>
> </form>
> {% endblock %}
> ```

🔍 **WHAT THIS MEANS, line by line**

- `{% if object %}Edit Post{% else %}New Post{% endif %}` — CBVs automatically provide a variable called `object` in the template context, which is `None` when creating something new, but IS the actual post when editing an existing one (used starting Part B). This lets ONE template file serve both the "create" and "edit" screens, showing the right heading for each.
- `<form method="post">` — remember from Session 1: **POST** is the HTTP method used specifically for submitting data (as opposed to GET, used for simply retrieving a page).
- `{% csrf_token %}` — **THIS LINE IS MANDATORY** on every single form you build in Django, or your form submission will fail. 🔍 **WHAT THIS MEANS: CSRF.** Cross-Site Request Forgery is an attack where a malicious website tricks a user's browser into secretly submitting a form to YOUR site without the user's knowledge (for example, silently deleting their account). Django protects against this by generating a unique, hidden, secret token for every form, and rejecting any submission that doesn't include the correct matching token. `{% csrf_token %}` inserts that hidden token automatically.
- `{{ form.as_p }}` — `CreateView` automatically builds a complete HTML form (all the correct `<input>`, `<textarea>`, `<select>` tags) based on the `fields` list we specified. `.as_p` is the simplest way to render it, wrapping each field in a `<p>` tag. We will replace this with a much more customized version in Session 11 — for today, this quick version is fine.

**Step 3 — Add the URL**

> 📄 **CODE** — `blog/urls.py`
> ```python
> from .views import PostListView, PostDetailView, PostCreateView, about, contact
>
> urlpatterns = [
>     path("", PostListView.as_view(), name="home"),
>     path("posts/new/", PostCreateView.as_view(), name="post_create"),
>     path("posts/<slug:slug>/", PostDetailView.as_view(), name="post_detail"),
>     path("about/", about, name="about"),
>     path("contact/", contact, name="contact"),
> ]
> ```

> ⚠️ **COMMON MISTAKES**
> - **URL ORDER MATTERS.** Notice `posts/new/` is listed BEFORE `posts/<slug:slug>/`. Django checks patterns top to bottom and stops at the first match. If `<slug:slug>/` came first, visiting `/posts/new/` would incorrectly match it too (treating "new" as if it were a slug!) and never reach our create view. Whenever you have a fixed-word URL and a variable-placeholder URL that could overlap, always put the fixed one first.

**Step 4 — Add a "New Post" link to the navbar**

> 📄 **CODE** — addition inside `<nav>` in `blog/templates/blog/base.html`
> ```html
> <a class="btn btn-outline-light btn-sm" href="{% url 'post_create' %}">New Post</a>
> ```

Visit `http://127.0.0.1:8000/posts/new/`, fill out the form, and click Save.

✅ **CHECKPOINT:** You should be redirected straight to your new post's own detail page, at its auto-generated slug URL — proof `get_success_url` worked correctly.

---

### Part B: Break, then the Update and Delete views (90 minutes)

**Step 1 — Write UpdateView and DeleteView**

> 📄 **CODE** — `blog/views.py` (add these)
> ```python
> from django.views.generic.edit import CreateView, UpdateView, DeleteView
>
> class PostUpdateView(UpdateView):
>     model = Post
>     fields = ["title", "content", "category", "tags", "status"]
>     template_name = "blog/post_form.html"
>
>     def get_success_url(self):
>         return reverse_lazy("post_detail", kwargs={"slug": self.object.slug})
>
> class PostDeleteView(DeleteView):
>     model = Post
>     template_name = "blog/post_confirm_delete.html"
>     success_url = reverse_lazy("home")
> ```

🔍 **WHAT THIS MEANS:**
- `UpdateView` works almost identically to `CreateView`, but instead of an empty form, it pre-fills the form with the EXISTING object's current values — Django figures out WHICH object to edit using the slug captured from the URL (same mechanism as `DetailView`).
- Notice `PostUpdateView` reuses the exact same `post_form.html` template as `PostCreateView` — this is exactly why we built that `{% if object %}` conditional heading earlier.
- `DeleteView` doesn't need a `fields` list at all (you're not editing anything, just confirming a deletion) — instead it shows a confirmation template, and only actually deletes the object once that confirmation form is submitted via POST.
- `success_url = reverse_lazy("home")` — after deleting, redirect to the homepage (there's no post detail page to redirect to anymore, since it's gone!). Note this is written as a plain class attribute here (not a method), because it doesn't depend on `self.object` the way the other two `get_success_url` methods did.

**Step 2 — Build the delete confirmation template**

🔍 **WHAT THIS MEANS: Why confirm before deleting?**

We NEVER want a single accidental click (or a GET request from, say, a search engine crawler following a link) to permanently delete data. `DeleteView` enforces this by requiring an actual POST submission (with a real button click) to actually perform the deletion — visiting the delete URL directly with a normal GET request just shows the confirmation page, nothing gets deleted yet.

> 📄 **CODE** — `blog/templates/blog/post_confirm_delete.html`
> ```html
> {% extends "blog/base.html" %}
> {% block title %}Delete Post{% endblock %}
> {% block content %}
> <h1>Delete "{{ object.title }}"?</h1>
> <p>This cannot be undone.</p>
> <form method="post">
>   {% csrf_token %}
>   <button type="submit" class="btn btn-danger">Yes, delete</button>
>   <a href="{% url 'post_detail' object.slug %}" class="btn btn-secondary">Cancel</a>
> </form>
> {% endblock %}
> ```

**Step 3 — Add the URLs**

> 📄 **CODE** — `blog/urls.py`
> ```python
> from .views import (
>     PostListView, PostDetailView, PostCreateView,
>     PostUpdateView, PostDeleteView, about, contact
> )
>
> urlpatterns = [
>     path("", PostListView.as_view(), name="home"),
>     path("posts/new/", PostCreateView.as_view(), name="post_create"),
>     path("posts/<slug:slug>/edit/", PostUpdateView.as_view(), name="post_edit"),
>     path("posts/<slug:slug>/delete/", PostDeleteView.as_view(), name="post_delete"),
>     path("posts/<slug:slug>/", PostDetailView.as_view(), name="post_detail"),
>     path("about/", about, name="about"),
>     path("contact/", contact, name="contact"),
> ]
> ```

> ⚠️ **COMMON MISTAKES:** Again, order matters — `posts/<slug:slug>/edit/` and `posts/<slug:slug>/delete/` must come BEFORE the plain `posts/<slug:slug>/` pattern, for the same reason as before.

**Step 4 — Add Edit/Delete buttons to the detail page**

> 📄 **CODE** — addition to `blog/templates/blog/post_detail.html`, inside the `content` block
> ```html
> <a href="{% url 'post_edit' post.slug %}" class="btn btn-sm btn-outline-secondary">Edit</a>
> <a href="{% url 'post_delete' post.slug %}" class="btn btn-sm btn-outline-danger">Delete</a>
> ```

✅ **CHECKPOINT:** Visit any post's detail page. Click "Edit," change the title, save — confirm you land back on the detail page with the new title showing. Then click "Delete," confirm, and verify you land back on the homepage with that post now gone from the list.

---

### Part C: Full CRUD regression testing (90 minutes)

Work through this checklist as a class, everyone testing on their own machine:

- [ ] Create a brand new post with a category and 2 tags. Confirm it appears correctly on the homepage.
- [ ] Create a post with NO category and NO tags. Confirm the detail page doesn't error out (recall `{% if post.category %}` from Session 8).
- [ ] Edit a post's title. Confirm the URL slug does NOT change (our `save()` method only generates a slug if one doesn't already exist — check this is true by re-reading the Session 5 code together).
- [ ] Try visiting `/posts/some-fake-slug-that-does-not-exist/` directly — confirm you get a proper 404 page, not a server crash.
- [ ] Delete a post, then click your browser's Back button and try clicking "Delete" again on the same (now-gone) post — confirm you get a 404 rather than a crash (this works automatically because `DeleteView`, like `DetailView`, uses `get_object_or_404`-style logic internally).
- [ ] Create 10+ published posts total (working with a partner, splitting the work) so Session 11 onward has plenty of realistic data to work with.

### Part D: Why this needs to change eventually (15 minutes, discussion)

Before wrapping up, the instructor leads a short discussion: right now, ANYONE visiting our site can create, edit, or delete ANY post — including posts they didn't write. Ask the class: "Is this a problem? Why?" Write down 2-3 answers on the whiteboard (e.g., "someone could delete all our content," "there's no way to know who wrote what"). Tell students explicitly: **we are fixing this in Session 15**, once we've learned how logins work (Session 14 first).

**End-of-session commit & push to GitHub:**

> 💻 **TYPE THIS** (in VS Code's integrated terminal — or use the Source Control panel, both explained in Session 1)
> ```
> git add .
> git commit -m "Add create, edit, delete views for posts (full CRUD, not yet secured)"
> git push
> ```

---

---
*Full code for this session is in [`solution/`](./solution/).*