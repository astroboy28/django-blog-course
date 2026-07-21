# Module 04 — September 8 (3 hours)

**Part of:** PostgreSQL, Models, Migrations

[⬅ Back to course overview](../README.md)

---

## Session 4 · September 8 (3 hours)

### Part A: Why do we need a database at all? (20 minutes, discussion)

🔍 **WHAT THIS MEANS: Databases**

Everything we've built so far disappears the moment you stop the server — we've had no way to permanently store information like "here are the blog posts users have written." A **database** is a program specifically designed to store data permanently, safely, and in an organized way, so it survives even after you close everything down and turn your computer off.

We're going to use **PostgreSQL** (often just called "Postgres") — a free, extremely popular, production-grade database. Django could also use a simpler built-in database called SQLite, but we're using real PostgreSQL from day one because that's what you'll use in actual jobs and real deployed projects — no need to "relearn" a different database later.

🔍 **WHAT THIS MEANS: Tables, rows, and columns**

A database organizes data into **tables** — think of a table exactly like a spreadsheet. Each **column** is a category of information (like "Title," "Content," "Date Created"). Each **row** is one individual record (one specific blog post). We are about to create a table called `blog_post` that will hold every blog post ever written on our site.

---

### Part B: Creating our real database (40 minutes, hands-on)

🔍 **WHAT THIS MEANS: psql**

`psql` is PostgreSQL's own command-line tool for talking directly to the database — separate from our project's terminal commands. We use it briefly today to create an empty database and a "user account" for Django to log in with, then we won't touch it directly very often after this.

**Step 1 — Open psql**

> 💻 **TYPE THIS**
> ```
> psql -U postgres
> ```
> You'll be asked for the password you set during PostgreSQL installation. Type it (it won't show characters on screen — that's normal for password prompts) and press Enter.

✅ **CHECKPOINT:** Your terminal prompt should now start with `postgres=#` — this means you're "inside" PostgreSQL's own command tool, not your regular terminal anymore. Every command from here needs a semicolon `;` at the end.

**Step 2 — Create a database and a user account for our project**

> 💻 **TYPE THIS** (type each line, press Enter after each one)
> ```sql
> CREATE DATABASE djangoblog_db;
> CREATE USER djangoblog_user WITH PASSWORD 'change_me';
> ALTER ROLE djangoblog_user SET client_encoding TO 'utf8';
> GRANT ALL PRIVILEGES ON DATABASE djangoblog_db TO djangoblog_user;
> ```

🔍 **WHAT THIS MEANS, line by line**

- `CREATE DATABASE djangoblog_db;` — makes a brand new, completely empty database named `djangoblog_db`. Right now it has zero tables in it.
- `CREATE USER djangoblog_user WITH PASSWORD 'change_me';` — PostgreSQL requires a username/password to connect, separate from your computer's own login. We're creating a dedicated account just for our Django app to use. (In a real production project you'd pick a much stronger password than `change_me` — we're using something memorable for learning purposes.)
- `ALTER ROLE ... SET client_encoding TO 'utf8';` — makes sure text (including emoji, non-English characters, etc.) is stored correctly. This is boilerplate you can copy every time you set up a new Django+Postgres project.
- `GRANT ALL PRIVILEGES...` — gives our new user permission to read/write/create tables inside `djangoblog_db`. Without this line, Django would connect successfully but fail the moment it tried to actually create a table.

**Step 3 — Exit psql**

> 💻 **TYPE THIS**
> ```
> \q
> ```
> This returns you to your normal terminal (make sure `(venv)` still shows — if not, `cd` back into your project and reactivate).

> ⚠️ **COMMON MISTAKES**
> - `psql: command not found` — PostgreSQL's `bin` folder isn't in your system PATH. On Windows, search "Environment Variables," find `Path`, and add something like `C:\Program Files\PostgreSQL\16\bin`. On Mac with Homebrew, try `brew install postgresql@16` then close and reopen VS Code's integrated terminal panel (this refreshes its PATH).
> - Forgetting the semicolon `;` — psql will just show a `-#` prompt waiting for you to finish the command. Just type `;` and press Enter to complete it.

---

### Part C: Connecting Django to PostgreSQL (40 minutes)

**Step 1 — Store our database credentials safely**

Remember the empty `.env` file we made in Session 1? Open it now and add:

> 📄 **CODE** — `.env`
> ```
> DB_NAME=djangoblog_db
> DB_USER=djangoblog_user
> DB_PASSWORD=change_me
> DB_HOST=localhost
> DB_PORT=5432
> ```

🔍 **WHAT THIS MEANS:** We NEVER want passwords typed directly inside our actual Python code, because that code often gets shared (uploaded to GitHub, shown to classmates, etc). Instead, we keep secrets in this separate `.env` file, which — remember Session 1's `.gitignore` — Git is specifically told to never save or share. `DB_HOST=localhost` means "the database is running on this same computer." `DB_PORT=5432` is PostgreSQL's standard "door number" that programs use to connect to it — 5432 is the default for every Postgres install, so you rarely need to change it.

**Step 2 — Load those secrets into Django's settings**

Open `config/settings.py`. Near the very top, add:

> 📄 **CODE** — `config/settings.py` (top of file)
> ```python
> import os
> from dotenv import load_dotenv
> load_dotenv()
> ```

🔍 **WHAT THIS MEANS:** `load_dotenv()` reads your `.env` file and makes those values available to Python through `os.getenv("VARIABLE_NAME")`, which we'll use next.

Now find the `DATABASES` section (Django auto-generated one using SQLite by default) and replace it entirely:

> 📄 **CODE** — `config/settings.py`
> ```python
> DATABASES = {
>     "default": {
>         "ENGINE": "django.db.backends.postgresql",
>         "NAME": os.getenv("DB_NAME"),
>         "USER": os.getenv("DB_USER"),
>         "PASSWORD": os.getenv("DB_PASSWORD"),
>         "HOST": os.getenv("DB_HOST"),
>         "PORT": os.getenv("DB_PORT"),
>     }
> }
> ```

🔍 **WHAT THIS MEANS:** This dictionary tells Django exactly how to log into our database — which "engine" (type of database) to speak, and the credentials we just put in `.env`. Notice the code never contains the literal password `change_me` anywhere — it's pulled in from `.env` at runtime.

**Step 3 — Test the connection**

> 💻 **TYPE THIS**
> ```
> python manage.py migrate
> ```

🔍 **WHAT THIS MEANS:** We'll explain "migrate" properly in Session 5 — for today, just know this command is Django's way of building all its built-in required tables (things like the login system) inside your database. If it completes with a list of lines like `Applying auth.0001_initial... OK`, **your Django project successfully connected to real PostgreSQL for the first time.** This is a big milestone.

✅ **CHECKPOINT:** Open `psql -U djangoblog_user -d djangoblog_db` (password `change_me`), then type `\dt` and press Enter — you should see a list of tables Django just created (`auth_user`, `django_session`, etc.), even though we haven't written a single Model yet ourselves. Type `\q` to exit.

> ⚠️ **COMMON MISTAKES**
> - `django.db.utils.OperationalError: connection to server... failed` — usually means PostgreSQL isn't actually running. On Windows, check the "Services" app for "postgresql-x64-16" and make sure it's started. On Mac, run `brew services start postgresql@16`.
> - `FATAL: password authentication failed` — double check the password in `.env` exactly matches what you typed in `CREATE USER ... WITH PASSWORD`.

---

### Part D: Writing our first Model (60 minutes)

🔍 **WHAT THIS MEANS: What is a Model, really?**

A Django **Model** is a Python class that describes ONE table in the database. Every attribute you write inside the class becomes one COLUMN in that table. Django then automatically writes all the complicated database instructions for you — you never have to type raw SQL yourself for basic operations.

**Step 1 — Write the `Post` model**

Open `blog/models.py` (an almost-empty file Django already created):

> 📄 **CODE** — `blog/models.py`
> ```python
> from django.db import models
>
> class Post(models.Model):
>     title = models.CharField(max_length=200)
>     content = models.TextField()
>     created_at = models.DateTimeField(auto_now_add=True)
>     updated_at = models.DateTimeField(auto_now=True)
>
>     def __str__(self):
>         return self.title
> ```

🔍 **WHAT THIS MEANS, line by line**

- `from django.db import models` — borrows Django's toolbox of field types (`CharField`, `TextField`, etc.)
- `class Post(models.Model):` — defines a new Model named `Post`. `(models.Model)` means "this class inherits all of Django's built-in database powers" — we get save/delete/query abilities for free just by writing `(models.Model)` here.
- `title = models.CharField(max_length=200)` — a column named `title` that holds short text, with a hard limit of 200 characters. `CharField` ALWAYS requires `max_length` — this is a common beginner error to forget.
- `content = models.TextField()` — a column for long-form text (a blog post's body). Unlike `CharField`, `TextField` has no length limit, which is exactly what we want for post content.
- `created_at = models.DateTimeField(auto_now_add=True)` — a column that stores date+time. `auto_now_add=True` means "automatically fill this in with the current moment the FIRST time this row is created, and then never change it again."
- `updated_at = models.DateTimeField(auto_now=True)` — similar, but `auto_now=True` means "update this to the current moment EVERY time this row is saved" — useful for showing "last edited" info later.
- `def __str__(self):` and `return self.title` — this is a special Python method that controls how a `Post` object displays itself as text (for example, in Django's admin panel, which we build in Session 6). Without this, Django would show something unhelpful like `Post object (1)` instead of the post's actual title.

**Step 2 — Create the database table for this Model**

We write the migrations workflow properly in Session 5 — for now, run these two commands and trust the process:

> 💻 **TYPE THIS**
> ```
> python manage.py makemigrations
> python manage.py migrate
> ```

You should see something like `Migrations for 'blog': ... Create model Post` followed by `Applying blog.0001_initial... OK`.

✅ **CHECKPOINT for the session:** Run `python manage.py migrate` one final time — it should say "No migrations to apply," confirming everything is up to date. Commit and push your work:

> 💻 **TYPE THIS** (in VS Code's integrated terminal, or use the Source Control panel)
> ```
> git add .
> git commit -m "Connect Django to PostgreSQL and create the Post model"
> git push
> ```

---

---
*Full code for this session is in [`solution/`](./solution/).*