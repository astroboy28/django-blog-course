# Module 05 — September 10 (3 hours)

**Part of:** PostgreSQL, Models, Migrations

[⬅ Back to course overview](../README.md)

---

## Session 5 · September 10 (3 hours)

### Part A: Understanding migrations properly (60 minutes)

🔍 **WHAT THIS MEANS: Migrations, explained fully**

Last session, we ran `makemigrations` and `migrate` without fully explaining them — today we open that black box.

A **migration** is a small Python file that describes ONE change to your database structure (e.g., "add this table" or "add this column"). Migrations exist because your database structure will change many times as your project grows, and you need a reliable, ordered history of those changes — similar to how Git keeps a history of your code changes.

The two commands work as a pair:
- `python manage.py makemigrations` — Django COMPARES your `models.py` file against the last-known database structure, and WRITES a new migration file describing the difference. **This step does NOT touch your actual database at all** — it only creates a plan, saved as a file.
- `python manage.py migrate` — Django READS any migration files that haven't been applied yet, and actually RUNS them against your real database, making the real changes.

Think of `makemigrations` as writing a recipe, and `migrate` as actually cooking it.

**Step 1 — See a migration file with your own eyes**

In VS Code, open the folder `blog/migrations/` — you'll see a file named something like `0001_initial.py` (created automatically last session when we ran `makemigrations` for the first time). Open it and look — it's just Python code describing "create a table called Post with these columns." You will basically never hand-write these files yourself; Django generates them for you.

**Step 2 — See the raw SQL Django will actually run**

> 💻 **TYPE THIS**
> ```
> python manage.py sqlmigrate blog 0001
> ```

🔍 **WHAT THIS MEANS:** This shows you the actual `CREATE TABLE` SQL statement Django will send to PostgreSQL for migration `0001` — proving migrations aren't "magic," they're just Django writing SQL for you automatically so you don't have to write it by hand.

---

### Part B: Evolving our Post model (60 minutes)

Real projects change their Models constantly as requirements evolve. Let's practice that muscle now, before our Model becomes more complicated.

**Step 1 — Add a status field and a slug field**

🔍 **WHAT THIS MEANS: Slugs**

A **slug** is a URL-friendly version of a title — lowercase, spaces replaced with hyphens, no special characters. For example, the title "Hello World!" becomes the slug `hello-world`. We'll use slugs to build pretty web addresses for each post, like `/posts/hello-world/`, instead of ugly ones like `/posts/1/`.

Update `blog/models.py`:

> 📄 **CODE** — `blog/models.py`
> ```python
> from django.db import models
>
> class Post(models.Model):
>     STATUS_CHOICES = [("draft", "Draft"), ("published", "Published")]
>
>     title = models.CharField(max_length=200)
>     slug = models.SlugField(unique=True, blank=True)
>     content = models.TextField()
>     status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="published")
>     created_at = models.DateTimeField(auto_now_add=True)
>     updated_at = models.DateTimeField(auto_now=True)
>
>     def __str__(self):
>         return self.title
> ```

🔍 **WHAT THIS MEANS, new lines only**

- `STATUS_CHOICES = [("draft", "Draft"), ("published", "Published")]` — a list of allowed options. Each pair is `(value_saved_in_database, text_shown_to_humans)`. This lets us later add a "Draft" mode for posts a user isn't ready to publish yet (used starting Session 16).
- `slug = models.SlugField(unique=True, blank=True)` — `SlugField` is a specialized `CharField` that only allows URL-safe characters. `unique=True` means no two posts in the whole database can share the same slug (PostgreSQL will reject it if you try). `blank=True` means this field is ALLOWED to be empty when a form is submitted — we'll auto-generate it ourselves in code in a moment, so the user never has to type it manually.
- `status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="published")` — a text field restricted to the options we defined above, defaulting to `"published"` if not specified.

**Step 2 — Run the migration commands**

> 💻 **TYPE THIS**
> ```
> python manage.py makemigrations
> ```

You'll be interrupted with a prompt like this, because we already have posts... wait, actually we don't have any posts yet (we haven't created any), so Django likely won't ask for a default value this time — but if it DOES ask (because you experiment with adding a required field later), here's what to do:

> ⚠️ **COMMON MISTAKES — "Django is asking me to provide a default"**
> This happens when you add a NEW required field to a Model that ALREADY has existing rows of data — Django needs to know what value to put in that column for the rows that already exist. You'll see options like:
> ```
> It is impossible to add a non-nullable field...
> 1) Provide a one-off default now
> 2) Quit and manually define a default in models.py
> ```
> For learning purposes, typing `1` and then providing something simple (like an empty string `''`) is fine. In real projects, you'd more carefully think through what makes sense.

> 💻 **TYPE THIS**
> ```
> python manage.py migrate
> ```

**Step 3 — Auto-generate the slug in code**

We don't want to make users type their own slug — let's generate it automatically from the title, right before saving.

Update `blog/models.py` again, adding an import at the top and a new method inside the class:

> 📄 **CODE** — `blog/models.py`
> ```python
> from django.db import models
> from django.utils.text import slugify
>
> class Post(models.Model):
>     STATUS_CHOICES = [("draft", "Draft"), ("published", "Published")]
>
>     title = models.CharField(max_length=200)
>     slug = models.SlugField(unique=True, blank=True)
>     content = models.TextField()
>     status = models.CharField(max_length=10, choices=STATUS_CHOICES, default="published")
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

- `from django.utils.text import slugify` — borrows Django's built-in slug-making tool, which handles all the messy text conversion for us (lowercase, replacing spaces, stripping punctuation).
- `def save(self, *args, **kwargs):` — this OVERRIDES the built-in `save()` method every Model already has. In plain English: "whenever ANY code calls `.save()` on a Post, run MY custom instructions first, then still do the normal saving Django would have done anyway."
- `if not self.slug:` — checks "does this post not already have a slug?" (an empty string counts as "not," in Python).
- `self.slug = slugify(self.title)` — if there's no slug yet, generate one from the title right now.
- `super().save(*args, **kwargs)` — this is critically important: it calls the ORIGINAL `save()` method that Django provides, actually writing the row to the database. If you forget this line, your post would never actually get saved at all! `*args, **kwargs` is Python's way of saying "pass along whatever extra information was given to this method, unchanged" — you don't need to fully understand this syntax yet, just know it needs to be there.

We don't have a way to actually create a `Post` through the browser yet (that comes in Topic 5) — but we CAN test this right now using Django's interactive shell.

---

### Part C: Migration hygiene rules (30 minutes, discussion + practice)

🔍 **WHAT THIS MEANS: Rules for migrations you must never break**

1. **Never hand-edit a migration file that has already been applied** (already run through `migrate` successfully). If you need to change something, create a NEW migration instead — think of migrations like entries in a diary: you don't go back and rewrite yesterday's entry, you write a new one today.
2. **Always run `makemigrations` immediately after changing `models.py`**, before you forget. It's an easy step to skip, and if you skip it, your database silently falls out of sync with your code.
3. **Commit your migration files to Git.** They are actual code, not disposable — they ARE the history of how your database structure evolved.

**Practice exercise (20 min):** In pairs, one student adds a new (temporary, throwaway) field to `Post` like `views_count = models.IntegerField(default=0)`, runs `makemigrations` and `migrate`, then confirms the new column exists using `psql \d blog_post`. Then delete the field and migrate again, to see a migration that REMOVES a column. This is purely for practice — we won't keep `views_count` for our real project.

**End-of-session commit & push to GitHub:**

> 💻 **TYPE THIS** (in VS Code's integrated terminal — or use the Source Control panel, both explained in Session 1)
> ```
> git add .
> git commit -m "Add status and auto-generated slug to Post model"
> git push
> ```

---

---
*Full code for this session is in [`solution/`](./solution/).*