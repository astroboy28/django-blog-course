# Module 09 — September 16 (3 hours)

**Part of:** List View, Detail View, Create, Edit, Delete, Class-Based Views

[⬅ Back to course overview](../README.md)

---

## Session 9 · September 16 (3 hours)

### Part A: Why Class-Based Views exist (20 minutes)

🔍 **WHAT THIS MEANS: Class-Based Views (CBVs)**

Everything we've written so far uses **function-based views (FBVs)** — plain Python functions. Django ALSO offers **class-based views (CBVs)** — the same idea, but written as Python classes instead. For extremely common patterns (show a list, show one item, create/edit/delete an item), Django provides ready-made "generic" CBVs that already contain most of the logic we've been hand-writing ourselves — pagination, 404 handling, and more, built in.

Nothing about our SITE will look different to a visitor after this session — we are purely refactoring (rewriting existing working code in a cleaner way) to save ourselves a lot of repetitive typing for the create/edit/delete views coming in Session 10.

---

### Part B: Refactoring post_list into a ListView (60 minutes)

**Step 1 — Rewrite the view as a class**

Update `blog/views.py`:

> 📄 **CODE** — `blog/views.py`
> ```python
> from django.shortcuts import render, get_object_or_404
> from django.views.generic import ListView, DetailView
> from .models import Post
>
> class PostListView(ListView):
>     model = Post
>     template_name = "blog/post_list.html"
>     context_object_name = "page_obj"
>     paginate_by = 6
>
>     def get_queryset(self):
>         return Post.objects.filter(status="published").order_by("-created_at")
>
> class PostDetailView(DetailView):
>     model = Post
>     template_name = "blog/post_detail.html"
>     context_object_name = "post"
>
>     def get_queryset(self):
>         return Post.objects.filter(status="published")
>
> def about(request):
>     return render(request, "blog/about.html", {"team": "DjangoBlog Team"})
>
> def contact(request):
>     return render(request, "blog/contact.html")
> ```

🔍 **WHAT THIS MEANS, piece by piece**

- `class PostListView(ListView):` — `ListView` is one of Django's built-in generic CBVs, specifically designed for "show many objects." By writing `(ListView)`, our class inherits ALL of `ListView`'s default behavior for free — we only need to describe what's DIFFERENT about our specific case.
- `model = Post` — tells `ListView` which Model to list.
- `template_name = "blog/post_list.html"` — tells it which template file to use (otherwise it would guess a default name we don't want).
- `context_object_name = "page_obj"` — by default, `ListView` would hand the template a variable simply called `object_list`, but our template already expects the name `page_obj` (from Session 8) — this line renames it, so we don't have to touch our existing template at all.
- `paginate_by = 6` — this ONE line replaces the entire manual `Paginator` code we wrote by hand in Session 8! `ListView` automatically paginates for us, and it even automatically fills in ALL the same `has_next`, `has_previous`, `next_page_number` etc. properties our template already relies on.
- `def get_queryset(self):` — this is a method we're OVERRIDING (similar concept to overriding `save()` back in Session 5). By default, `ListView` would show every single row with no filtering — we override this method to say "actually, only give me published posts, newest first."
- `class PostDetailView(DetailView):` — `DetailView` is the built-in generic CBV for "show one specific object." It automatically knows how to read a slug (or id) from the URL and fetch the matching object, doing the same job as our old `get_object_or_404` call automatically, AND automatically returning a proper 404 if nothing matches.

**Step 2 — Update the URLs to use `.as_view()`**

> 📄 **CODE** — `blog/urls.py`
> ```python
> from django.urls import path
> from .views import PostListView, PostDetailView, about, contact
>
> urlpatterns = [
>     path("", PostListView.as_view(), name="home"),
>     path("posts/<slug:slug>/", PostDetailView.as_view(), name="post_detail"),
>     path("about/", about, name="about"),
>     path("contact/", contact, name="contact"),
> ]
> ```

🔍 **WHAT THIS MEANS:** Function-based views are just called directly (`views.post_list`), but class-based views must be called through `.as_view()` — this is special Django syntax that converts our class into something Django's URL system can actually call like a function. Just remember: FBV → no `.as_view()`. CBV → always needs `.as_view()`.

**Step 3 — Test everything still works exactly the same**

Refresh `http://127.0.0.1:8000/` and click into a post. Nothing should LOOK different — but under the hood, we're now using far less code to do the same job. Confirm pagination still works too.

> ⚠️ **COMMON MISTAKES**
> - Forgetting `.as_view()` in `urls.py` produces a confusing error about the view not being callable — if you see this, check you added `.as_view()` after both `PostListView` and `PostDetailView`.

---

### Part C: Adding extra context data (40 minutes)

Sometimes a page needs to show MORE than just the main list — like a sidebar of categories. `ListView` gives us a hook for that.

> 📄 **CODE** — `blog/views.py` (update `PostListView`)
> ```python
> from .models import Post, Category
>
> class PostListView(ListView):
>     model = Post
>     template_name = "blog/post_list.html"
>     context_object_name = "page_obj"
>     paginate_by = 6
>
>     def get_queryset(self):
>         return Post.objects.filter(status="published").order_by("-created_at")
>
>     def get_context_data(self, **kwargs):
>         context = super().get_context_data(**kwargs)
>         context["categories"] = Category.objects.all()
>         return context
> ```

🔍 **WHAT THIS MEANS:**
- `def get_context_data(self, **kwargs):` — this method builds the full dictionary of data handed to the template (remember the dictionary we passed manually in `render()` back in Session 2? — CBVs build this same kind of dictionary automatically, and this method lets us ADD to it).
- `context = super().get_context_data(**kwargs)` — first, get the normal default context that `ListView` would have built anyway (which already includes `page_obj`, thanks to our earlier settings).
- `context["categories"] = Category.objects.all()` — then, add one more entry: every category, so our template can build a sidebar.
- `return context` — hand back the combined dictionary.

Add a simple sidebar to `blog/templates/blog/post_list.html`, just above the closing `{% endblock %}`:

> 📄 **CODE** — addition to `blog/templates/blog/post_list.html`
> ```html
> <hr>
> <h5>Categories</h5>
> <ul class="list-unstyled">
>   {% for category in categories %}
>     <li>{{ category.name }} ({{ category.posts.count }})</li>
>   {% endfor %}
> </ul>
> ```

🔍 **WHAT THIS MEANS:** `{{ category.posts.count }}` uses the `related_name="posts"` we set up back in Session 7, then calls `.count()` on it — showing how many posts belong to each category, right in the template, no extra view code required.

**End-of-session commit & push to GitHub:**

> 💻 **TYPE THIS** (in VS Code's integrated terminal — or use the Source Control panel, both explained in Session 1)
> ```
> git add .
> git commit -m "Refactor list/detail views to CBVs; add category sidebar"
> git push
> ```

---

---
*Full code for this session is in [`solution/`](./solution/).*