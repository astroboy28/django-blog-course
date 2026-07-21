# Module 08 — September 15 (3 hours)

**Part of:** List View, Detail View, Create, Edit, Delete, Class-Based Views

[⬅ Back to course overview](../README.md)

---

## Session 8 · September 15 (3 hours)

### Part A: Building the real post list page (90 minutes)

🔍 **WHAT THIS MEANS: Why now?**

For the last several sessions we've only viewed our data through the admin dashboard, which is a tool meant for YOU (the site owner), not for regular visitors. Today we finally build the page a real visitor would see — a public list of blog posts.

**Step 1 — Write the view**

Update `blog/views.py`:

> 📄 **CODE** — `blog/views.py`
> ```python
> from django.core.paginator import Paginator
> from django.shortcuts import render
> from .models import Post
>
> def post_list(request):
>     posts = Post.objects.filter(status="published").order_by("-created_at")
>     paginator = Paginator(posts, 6)
>     page_number = request.GET.get("page")
>     page_obj = paginator.get_page(page_number)
>     return render(request, "blog/post_list.html", {"page_obj": page_obj})
> ```

🔍 **WHAT THIS MEANS, line by line**

- `from django.core.paginator import Paginator` — borrows Django's built-in pagination tool.
- `posts = Post.objects.filter(status="published").order_by("-created_at")` — get only PUBLISHED posts (never show drafts publicly), newest first. Remember this is still "lazy" (Session 6) — no database call has happened yet.
- `paginator = Paginator(posts, 6)` — creates a paginator that will split `posts` into pages of 6 items each. You can pick a different number if you want.
- `page_number = request.GET.get("page")` — reads the `page` value from the URL's query string. 🔍 **WHAT'S a query string?** It's the part of a URL after a `?`, like `?page=2` — this is how a webpage receives extra small pieces of information through a GET request. If no `page` parameter is present in the URL, `.get("page")` safely returns `None` instead of crashing.
- `page_obj = paginator.get_page(page_number)` — actually fetches the correct "slice" of posts for the requested page. If `page_number` is invalid or missing, it safely defaults to page 1.
- `return render(...)` — sends `page_obj` to the template under the name `page_obj`.

**Step 2 — Update the URL**

> 📄 **CODE** — `blog/urls.py`
> ```python
> from django.urls import path
> from . import views
>
> urlpatterns = [
>     path("", views.post_list, name="home"),
>     path("about/", views.about, name="about"),
>     path("contact/", views.contact, name="contact"),
> ]
> ```

🔍 **WHAT THIS MEANS:** We changed the homepage (`""`) to now call `views.post_list` instead of the old `views.home` — the homepage IS now the blog post list. We kept the URL's `name="home"` the same, so every `{% url 'home' %}` tag we've already written across our templates automatically still works, pointing to the new view, without us needing to hunt down and edit every navbar link.

**Step 3 — Build the template**

> 📄 **CODE** — `blog/templates/blog/post_list.html`
> ```html
> {% extends "blog/base.html" %}
> {% block title %}Home{% endblock %}
> {% block content %}
> <div class="row">
>   {% for post in page_obj %}
>     <div class="col-md-4 mb-4">
>       <div class="card h-100">
>         <div class="card-body">
>           <h5 class="card-title">{{ post.title }}</h5>
>           <p class="card-text">{{ post.content|truncatewords:20 }}</p>
>           <a href="{% url 'post_detail' post.slug %}" class="btn btn-primary">Read more</a>
>         </div>
>       </div>
>     </div>
>   {% empty %}
>     <p>No posts yet.</p>
>   {% endfor %}
> </div>
>
> <nav>
>   <ul class="pagination">
>     {% if page_obj.has_previous %}
>       <li class="page-item"><a class="page-link" href="?page={{ page_obj.previous_page_number }}">Previous</a></li>
>     {% endif %}
>     <li class="page-item disabled"><span class="page-link">Page {{ page_obj.number }} of {{ page_obj.paginator.num_pages }}</span></li>
>     {% if page_obj.has_next %}
>       <li class="page-item"><a class="page-link" href="?page={{ page_obj.next_page_number }}">Next</a></li>
>     {% endif %}
>   </ul>
> </nav>
> {% endblock %}
> ```

🔍 **WHAT THIS MEANS, new template concepts**

- `{% for post in page_obj %} ... {% endfor %}` — a loop. For every post in this page's slice of results, repeat everything between the tags, with `post` referring to the current one.
- `{{ post.content|truncatewords:20 }}` — the pipe character `|` applies a **filter** to a variable, transforming how it displays. `truncatewords:20` means "show only the first 20 words, then add `...`" — this keeps our post cards from becoming giant walls of text.
- `{% empty %}` — a special piece of the `for` loop tag: this block only shows if the loop had ZERO items to iterate over. Very handy for "no results" messages.
- `{% url 'post_detail' post.slug %}` — this is like the `{% url %}` tag from before, but now passing an EXTRA argument (`post.slug`) — because the URL pattern we're about to create needs a slug to know WHICH post to show. We haven't built `post_detail` yet — that's Part B.
- `page_obj.has_previous`, `page_obj.previous_page_number`, `page_obj.has_next`, `page_obj.next_page_number`, `page_obj.number`, `page_obj.paginator.num_pages` — these are all automatically provided, ready-made properties that come bundled with the `page_obj` Django's Paginator gave us. We didn't have to calculate any of this math ourselves.

---

### Part B: Building the detail page (60 minutes)

**Step 1 — Write the view**

> 📄 **CODE** — `blog/views.py` (add this function)
> ```python
> from django.shortcuts import render, get_object_or_404
>
> def post_detail(request, slug):
>     post = get_object_or_404(Post, slug=slug, status="published")
>     return render(request, "blog/post_detail.html", {"post": post})
> ```

🔍 **WHAT THIS MEANS:**
- `def post_detail(request, slug):` — notice this view function accepts a SECOND parameter, `slug`. This will come from the URL itself (see the URL pattern below) — Django automatically hands it in.
- `get_object_or_404(Post, slug=slug, status="published")` — a Django shortcut meaning "try to find exactly one Post matching this slug AND published status. If found, give it to me. If NOT found, automatically send back a proper 404 response" (remember 404 from Session 1!) instead of your code crashing with an ugly error. This is much safer than manually using `Post.objects.get(...)`, which would crash your whole site with a server error if no match exists.

**Step 2 — Add the URL, with a slug placeholder**

> 📄 **CODE** — `blog/urls.py`
> ```python
> urlpatterns = [
>     path("", views.post_list, name="home"),
>     path("posts/<slug:slug>/", views.post_detail, name="post_detail"),
>     path("about/", views.about, name="about"),
>     path("contact/", views.contact, name="contact"),
> ]
> ```

🔍 **WHAT THIS MEANS:** `<slug:slug>` is a **path converter**. It means "match a URL-safe slug-shaped chunk of text right here, capture it, and pass it into the view function as a parameter named `slug`." So visiting `/posts/hello-world/` calls `post_detail(request, slug="hello-world")`.

**Step 3 — Build the template**

> 📄 **CODE** — `blog/templates/blog/post_detail.html`
> ```html
> {% extends "blog/base.html" %}
> {% block title %}{{ post.title }}{% endblock %}
> {% block content %}
> <h1>{{ post.title }}</h1>
> <p class="text-muted">{{ post.created_at|date:"M d, Y" }}</p>
> <p>{{ post.content }}</p>
> {% endblock %}
> ```

🔍 **WHAT THIS MEANS:** `{{ post.created_at|date:"M d, Y" }}` uses the `date` filter to format our raw date/time value into something human-readable, like "Sep 15, 2026," instead of a messy raw database timestamp.

✅ **CHECKPOINT:** Visit `http://127.0.0.1:8000/` — you should see cards for your published posts (drafts should NOT appear), with pagination controls at the bottom if you have more than 6 published posts. Click "Read more" on any card — it should take you to that post's own detail page, at a pretty URL like `/posts/hello-world/`.

> ⚠️ **COMMON MISTAKES**
> - Clicking "Read more" gives a 404 — double check the slug in the URL matches an ACTUAL slug in your database (view them in the admin), and that the post's `status` is `"published"`, not `"draft"`.
> - `NoReverseMatch` error mentioning `post_detail` — this means somewhere a `{% url 'post_detail' %}` tag is missing its required slug argument, or the URL name has a typo.

---

### Part C: Template tags and filters, deeper practice (30 minutes)

Quick reference table, discussed together as a class:

| Syntax | What it does | Example |
|---|---|---|
| `{{ variable }}` | Print a value | `{{ post.title }}` |
| `{% if condition %}...{% endif %}` | Conditional | `{% if post.category %}...{% endif %}` |
| `{% for x in list %}...{% endfor %}` | Loop | `{% for post in page_obj %}` |
| `{{ value|filter }}` | Transform a value | `{{ post.content|truncatewords:20 }}` |
| `{{ value|default:"N/A" }}` | Fallback if empty | `{{ post.category|default:"Uncategorized" }}` |

**Practice (in pairs):** Add `{% if post.category %}<span class="badge bg-secondary">{{ post.category.name }}</span>{% endif %}` to `post_detail.html`, so the category only shows if one is assigned (recall Session 7: category can be blank).

**End-of-session commit & push to GitHub:**

> 💻 **TYPE THIS** (in VS Code's integrated terminal — or use the Source Control panel, both explained in Session 1)
> ```
> git add .
> git commit -m "Add public post list (with pagination) and post detail pages"
> git push
> ```

---

---
*Full code for this session is in [`solution/`](./solution/).*