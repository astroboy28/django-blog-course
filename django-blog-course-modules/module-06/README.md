# Module 06 — September 11 (3 hours)

**Part of:** ORM, QuerySet, Relations, Admin Interface

[⬅ Back to course overview](../README.md)

---

## Session 6 · September 11 (3 hours)

### Part A: The Django shell — talking to your database with Python (60 minutes)

🔍 **WHAT THIS MEANS: The ORM**

**ORM** stands for **Object-Relational Mapper**. That's a fancy phrase for a simple idea: instead of writing raw SQL (a totally different language) to talk to your database, you write normal Python code, and Django translates it into SQL behind the scenes. `Post.objects.all()` in Python becomes `SELECT * FROM blog_post;` in SQL, automatically. This is the single biggest reason Django development feels fast — you stay in one language (Python) the entire time.

**Step 1 — Open the Django shell**

> 💻 **TYPE THIS**
> ```
> python manage.py shell
> ```

🔍 **WHAT THIS MEANS:** This opens a special interactive Python session that has your entire Django project already loaded and ready — unlike running plain `python`, this shell already knows about your Models and is connected to your real database. You'll see a prompt that looks like `>>>` — that's where you type Python code, one line at a time, and see results immediately.

**Step 2 — Import our Model**

> 💻 **TYPE THIS**
> ```python
> from blog.models import Post
> ```
> Press Enter. No output means it worked (Python is often silent on success).

**Step 3 — Create your first real blog post through code**

> 💻 **TYPE THIS**
> ```python
> Post.objects.create(title="Hello World", content="My first post!")
> ```

🔍 **WHAT THIS MEANS:** `Post.objects` is a special manager Django automatically attaches to every Model — it's your gateway to querying and creating rows. `.create(...)` builds a new `Post` AND immediately saves it to the database in one step (behind the scenes, this actually calls the custom `.save()` method we wrote in Session 5, so the slug gets auto-generated too!). You should see output like `<Post: Hello World>` — remember, that's our `__str__` method from Session 4 in action.

**Step 4 — Retrieve data (reading)**

> 💻 **TYPE THIS, one line at a time, observing the output after each**
> ```python
> Post.objects.all()
> Post.objects.get(id=1)
> Post.objects.filter(status="published")
> Post.objects.exclude(status="draft")
> Post.objects.order_by("-created_at")
> Post.objects.filter(title__icontains="hello")
> ```

🔍 **WHAT THIS MEANS, one at a time**

- `.all()` — get every single row in the table, as a list-like object called a QuerySet.
- `.get(id=1)` — get exactly ONE specific row, matching a specific condition (here, the row where the `id` column equals 1). If zero rows match, or more than one row matches, this raises an error — `.get()` is only for when you're certain exactly one result exists (like looking someone up by a unique ID).
- `.filter(status="published")` — get ALL rows matching a condition, as a QuerySet (could be zero, one, or many results — never raises an error for "no matches," it just returns an empty list-like result).
- `.exclude(status="draft")` — the opposite of filter: get all rows that DON'T match.
- `.order_by("-created_at")` — sort results. The minus sign `-` in front means "newest first" (descending); without the minus sign, it would be oldest first (ascending).
- `.filter(title__icontains="hello")` — the double-underscore `__icontains` is a "field lookup." This means "find rows where the title CONTAINS the text 'hello', ignoring uppercase/lowercase differences (that's what the `i` stands for)." There are many of these double-underscore lookups (`__gt`, `__lt`, `__startswith`, etc.) — we'll use several more throughout the course.

**Step 5 — Create a few more test posts, then explore**

> 💻 **TYPE THIS**
> ```python
> Post.objects.create(title="Learning Django", content="Django is fun so far.")
> Post.objects.create(title="PostgreSQL Basics", content="Databases store data in tables.", status="draft")
> Post.objects.count()
> ```
> `.count()` returns a plain number — how many rows currently match (here, all rows, since we didn't filter).

**Step 6 — Exit the shell**

> 💻 **TYPE THIS**
> ```python
> exit()
> ```

---

### Part B: QuerySets are lazy (30 minutes)

🔍 **WHAT THIS MEANS: Laziness**

This is a genuinely important, slightly mind-bending concept: when you write `Post.objects.filter(status="published")`, Django does **NOT** immediately go ask the database anything. It just builds up a description of the question you want to ask. The database is only actually contacted the moment you try to actually USE the results — like printing them, looping over them with a `for` loop, or converting them with `list()`.

**Why does this matter?** It lets you chain multiple filters together, and Django is smart enough to combine them into ONE efficient database question, instead of one question per line:

> 💻 **TYPE THIS in the shell** (`python manage.py shell`)
> ```python
> from blog.models import Post
> qs = Post.objects.filter(status="published")
> qs = qs.order_by("-created_at")
> # Nothing has touched the database yet at this point!
> list(qs)
> # NOW, right here, Django finally sends one single SQL question to PostgreSQL.
> ```

We'll make this even more concrete with Django Debug Toolbar in Part D.

---

### Part C: The Admin Interface (60 minutes)

🔍 **WHAT THIS MEANS: What is /admin/?**

Django ships with a complete, ready-made administrative dashboard — a webpage where you (or trusted staff) can view, add, edit, and delete database rows through a friendly web form, without writing any custom views or templates for it. It's one of Django's most famous features, and we get it almost entirely for free.

**Step 1 — Create a superuser account**

🔍 **WHAT THIS MEANS: Superuser**

A superuser is a special account with full permissions to access and manage the admin dashboard.

> 💻 **TYPE THIS**
> ```
> python manage.py createsuperuser
> ```
> You'll be asked for a username, an email (optional, can leave blank by pressing Enter), and a password (typed twice, hidden). Remember these — you'll use them constantly for the rest of the course.

> ⚠️ **COMMON MISTAKES**
> - "Password too short/common" warning — Django checks basic password strength. You can type `y` to bypass this warning for local learning purposes, but never do this for a real production site.

**Step 2 — Register the Post model with the admin**

Just creating a superuser isn't enough — Django's admin only manages Models you explicitly register with it. Open `blog/admin.py` (Django already created this file, currently almost empty):

> 📄 **CODE** — `blog/admin.py`
> ```python
> from django.contrib import admin
> from .models import Post
>
> @admin.register(Post)
> class PostAdmin(admin.ModelAdmin):
>     list_display = ("title", "status", "created_at")
>     list_filter = ("status",)
>     search_fields = ("title", "content")
>     prepopulated_fields = {"slug": ("title",)}
> ```

🔍 **WHAT THIS MEANS, line by line**

- `from .models import Post` — imports our Model (the single dot means "from the current app's folder").
- `@admin.register(Post)` — this is a **decorator** (a special Python syntax starting with `@` that modifies the function/class right below it). In plain English: "register the class below as the admin configuration for the `Post` model."
- `class PostAdmin(admin.ModelAdmin):` — customizes HOW `Post` appears inside the admin dashboard. Without writing this class at all (just registering with default settings), the admin would still work — this class just makes it nicer to use.
- `list_display = (...)` — which columns to show in the list view of all posts (instead of just showing the `__str__` title for every row).
- `list_filter = (...)` — adds a sidebar filter, letting you click "Draft" or "Published" to narrow the list.
- `search_fields = (...)` — adds a search box at the top that searches within these fields.
- `prepopulated_fields = {"slug": ("title",)}` — a nice touch: while typing a title into the admin's "add post" form, the slug field auto-fills itself live, in the browser, as you type (this is separate from — and in addition to — the `save()` auto-slug logic we wrote in Python).

**Step 3 — Log in and explore**

> 💻 **TYPE THIS**
> ```
> python manage.py runserver
> ```
> Visit `http://127.0.0.1:8000/admin/`, log in with your superuser credentials.

✅ **CHECKPOINT:** You should see "Blog" as a section with "Posts" underneath. Click into "Posts" — you should see the 3 posts you created earlier through the shell (Hello World, Learning Django, PostgreSQL Basics). Click "Add Post" and create 3–5 MORE posts through this web form (this seeds real data we'll use starting Session 8's list page). Try the search box and the status filter to confirm they work.

---

### Part D: Seeing the SQL your ORM code generates (30 minutes, optional but recommended)

🔍 **WHAT THIS MEANS: Django Debug Toolbar**

This is a free tool that adds a small sidebar to your pages (only visible to you, during development) showing exactly what SQL queries were run to build that page, and how long each one took. It turns the abstract "ORM translates to SQL" idea from Part A into something you can literally watch happen.

**Step 1 — Install it**

> 💻 **TYPE THIS**
> ```
> pip install django-debug-toolbar
> ```

**Step 2 — Register and configure it**

Add to `INSTALLED_APPS` in `config/settings.py`:

> 📄 **CODE** — `config/settings.py`
> ```python
> INSTALLED_APPS = [
>     # ...existing apps...
>     'blog',
>     'debug_toolbar',
> ]
>
> MIDDLEWARE = [
>     # ...existing middleware...
>     'debug_toolbar.middleware.DebugToolbarMiddleware',
> ]
>
> INTERNAL_IPS = ["127.0.0.1"]
> ```

🔍 **WHAT THIS MEANS:** `MIDDLEWARE` is a list of code that runs on EVERY request/response, in order, before your view even runs (things like security checks, session handling). We're adding one more link to that chain, specifically for the toolbar. `INTERNAL_IPS` tells the toolbar "only show yourself to requests coming from this address" (your own computer) — never show debug info to real random visitors.

Add to `config/urls.py`:

> 📄 **CODE** — `config/urls.py`
> ```python
> from django.contrib import admin
> from django.urls import path, include
> import debug_toolbar
>
> urlpatterns = [
>     path("admin/", admin.site.urls),
>     path("", include("blog.urls")),
>     path("__debug__/", include(debug_toolbar.urls)),
> ]
> ```

Refresh any page (like `/about/`) — you should see a small sidebar tab on the right edge of the browser window. Click "SQL" to see exactly which SQL statements were run to generate that page.

**End-of-session commit & push to GitHub:**

> 💻 **TYPE THIS** (in VS Code's integrated terminal — or use the Source Control panel, both explained in Session 1)
> ```
> git add .
> git commit -m "Set up admin interface and Debug Toolbar; seed sample posts"
> git push
> ```

---

---
*Full code for this session is in [`solution/`](./solution/).*