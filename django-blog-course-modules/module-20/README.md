# Module 20 — October 23 (6 hours)

**Part of:** Screen Consolidation, Bug Fixes, UI Improvements, Presentations & Reviews

[⬅ Back to course overview](../README.md)

---

## Session 20 · October 23 (6 hours)

*6-hour session — plan hourly breaks. This session prepares the app to run somewhere other than your own laptop.*

### Part A: Understanding DEBUG and why it matters (30 minutes)

🔍 **WHAT THIS MEANS: DEBUG = True vs. False**

Since Session 1, our project has had `DEBUG = True` in `settings.py` (Django's default when you create a new project). This gives us detailed, helpful error pages while developing — but it's DANGEROUS to leave on for a real, publicly-accessible website, because those detailed error pages can leak sensitive information (parts of your code, settings, even database structure) to any random visitor who happens to trigger an error. Every real deployed Django site MUST run with `DEBUG = False`.

---

### Part B: Settings hygiene for production (60 minutes)

**Step 1 — Make DEBUG and other sensitive settings environment-driven**

> 📄 **CODE** — `config/settings.py` (near the top, after `load_dotenv()`)
> ```python
> DEBUG = os.getenv("DEBUG", "False") == "True"
> ALLOWED_HOSTS = os.getenv("ALLOWED_HOSTS", "").split(",")
> SECRET_KEY = os.getenv("SECRET_KEY")
> ```

🔍 **WHAT THIS MEANS, line by line**

- `DEBUG = os.getenv("DEBUG", "False") == "True"` — reads a `DEBUG` value from our `.env` file. `os.getenv("DEBUG", "False")` means "get the DEBUG value, or default to the text `'False'` if it's missing entirely." We then compare it to the literal text `"True"` because environment variables are ALWAYS read as plain text/strings, never as Python's actual `True`/`False` boolean type — this comparison converts it properly.
- `ALLOWED_HOSTS = os.getenv("ALLOWED_HOSTS", "").split(",")` — 🔍 **WHAT THIS MEANS: ALLOWED_HOSTS.** This is a security setting listing which domain names/addresses are allowed to serve your Django site at all — it prevents a class of attack where someone tries to trick your server by pretending to be a different website. `.split(",")` turns a comma-separated text value (like `"127.0.0.1,localhost"`) into an actual Python list.
- `SECRET_KEY = os.getenv("SECRET_KEY")` — 🔍 **WHAT THIS MEANS: SECRET_KEY.** Django auto-generated a random `SECRET_KEY` for us back in Session 1, sitting in plain text directly inside `settings.py` this whole time. This key is used internally for critical security purposes (signing session cookies, password reset tokens like the ones we tested in Session 16, and more) — if this ever leaks publicly, it undermines a lot of Django's built-in security. We're moving it out into `.env`, matching the same secret-hiding pattern we've used for database credentials since Session 4.

**Step 2 — Update `.env` for local development**

> 📄 **CODE** — `.env`
> ```
> DB_NAME=djangoblog_db
> DB_USER=djangoblog_user
> DB_PASSWORD=change_me
> DB_HOST=localhost
> DB_PORT=5432
> DEBUG=True
> ALLOWED_HOSTS=127.0.0.1,localhost
> SECRET_KEY=your-long-random-existing-key-here
> ```

🔍 **WHAT THIS MEANS:** Copy your ACTUAL existing secret key — find the original auto-generated line still sitting in `config/settings.py` (something like `SECRET_KEY = 'django-insecure-...'`), copy just the key value into `.env` here, then DELETE that original hardcoded line from `settings.py` entirely, since it's now redundant (and would defeat the whole point if left in place).

✅ **CHECKPOINT:** Run `python manage.py runserver` and confirm everything still works locally exactly as before — we haven't changed any BEHAVIOR yet, only WHERE these values live.

**Step 3 — Set up static file serving for production with WhiteNoise**

🔍 **WHAT THIS MEANS: Why static files need special handling in production**

Remember `runserver` (Session 1) is explicitly a DEVELOPMENT-only tool, not meant for real traffic. In production, we typically use a different, more robust program called `gunicorn` to actually run Django (we install and try it in Part C) — but `gunicorn` doesn't know how to serve static files (our CSS from Session 3) on its own. **WhiteNoise** is a simple library that plugs this gap.

> 💻 **TYPE THIS**
> ```
> pip install whitenoise
> ```

> 📄 **CODE** — `config/settings.py`
> ```python
> MIDDLEWARE = [
>     "django.middleware.security.SecurityMiddleware",
>     "whitenoise.middleware.WhiteNoiseMiddleware",
>     # ...all your other existing middleware stays exactly where it was...
> ]
>
> STATICFILES_STORAGE = "whitenoise.storage.CompressedManifestStaticFilesStorage"
> ```

🔍 **WHAT THIS MEANS:** `WhiteNoiseMiddleware` MUST be placed directly after `SecurityMiddleware` and before everything else — this exact ordering matters for how Django processes each request. `CompressedManifestStaticFilesStorage` makes WhiteNoise automatically compress our CSS/JS files (making them load faster) and add unique version-fingerprints to their filenames (so browsers correctly reload them whenever we update our CSS, instead of stubbornly caching an old version forever).

---

### Part C: Break, then a guided deployment walkthrough (2 hours)

🔍 **WHAT THIS MEANS: This part is a live, guided demonstration**

Depending on class size and available infrastructure, the instructor will either walk through deploying to a real server (e.g., a small Vultr/DigitalOcean instance) live on a projector, or have students follow along deploying to a simpler managed platform (like Render or Railway) directly. Either way, the CONCEPTS below apply universally.

**Step 1 — Generate a requirements.txt**

🔍 **WHAT THIS MEANS: requirements.txt**

This is a plain text file listing every package our project needs (Django, psycopg2-binary, Pillow, etc.) and their exact versions — so anyone else (or a deployment server) can recreate our EXACT same virtual environment with one command, instead of us explaining it verbally.

> 💻 **TYPE THIS**
> ```
> pip freeze > requirements.txt
> ```

🔍 **WHAT THIS MEANS:** `pip freeze` lists everything currently installed in your active virtual environment; `>` redirects that output into a new file instead of printing it to the screen.

**Step 2 — The general deployment sequence (conceptual, followed live)**

1. Provision a server or create an account on a hosting platform.
2. Set the same environment variables from our `.env` file directly in the hosting platform's settings (never upload the actual `.env` file itself — remember, it's gitignored on purpose).
3. Install dependencies remotely: `pip install -r requirements.txt`
4. Collect static files:
   > 💻 **TYPE THIS**
   > ```
   > python manage.py collectstatic --noinput
   > ```
   🔍 **WHAT THIS MEANS:** This command gathers EVERY static file from every app into one single folder, ready for WhiteNoise to serve efficiently in production — a step we've never needed locally, since `runserver` handled static files informally on its own during development.
5. Apply migrations on the production database:
   > 💻 **TYPE THIS**
   > ```
   > python manage.py migrate
   > ```
6. Start the real production server:
   > 💻 **TYPE THIS**
   > ```
   > gunicorn config.wsgi:application --bind 0.0.0.0:8000
   > ```
   🔍 **WHAT THIS MEANS:** `gunicorn` is a production-grade "WSGI server" (WSGI is the standard interface Python web apps use to talk to a real server program) — unlike `runserver`, it can handle many simultaneous real visitors reliably and efficiently.
7. Point a domain name and set up HTTPS (usually handled automatically by modern hosting platforms).

*(The instructor will adapt the depth of this walkthrough to whatever hosting option is actually available for the class — this may be a full hands-on deploy for everyone, or a guided demo with students following key concepts rather than every keystroke, depending on available time and infrastructure access.)*

---

### Part D: Final UI polish pass (90 minutes)

**Step 1 — Custom error pages for 404 and 500**

Just like Session 16's custom 403 page, let's add matching custom pages for the two most common error codes.

> 📄 **CODE** — `blog/templates/blog/404.html`
> ```html
> {% extends "blog/base.html" %}
> {% block content %}
> <h1>404 — Page Not Found</h1>
> <p>The page you're looking for doesn't exist.</p>
> <a href="{% url 'home' %}" class="btn btn-primary">Go Home</a>
> {% endblock %}
> ```

> 📄 **CODE** — `blog/templates/blog/500.html`
> ```html
> {% extends "blog/base.html" %}
> {% block content %}
> <h1>500 — Something Went Wrong</h1>
> <p>We're working on it. Please try again shortly.</p>
> <a href="{% url 'home' %}" class="btn btn-primary">Go Home</a>
> {% endblock %}
> ```

🔍 **WHAT THIS MEANS:** Unlike our custom `handler403` (Session 16), Django AUTOMATICALLY looks for templates named exactly `404.html` and `500.html` at the root of your templates folder structure — no extra `handler404`/`handler500` lines needed in `urls.py` for these two specific codes, as long as `DEBUG = False`.

**Step 2 — Page titles, favicon, and a simple footer**

> 📄 **CODE** — `blog/templates/blog/base.html` (add a footer just before `</body>`, and confirm every page-specific template properly sets its own `{% block title %}` — do a quick audit across all templates)
> ```html
> <footer class="text-center text-muted py-4 mt-5 border-top">
>   <p>&copy; 2026 DjangoBlog. Built as a learning project.</p>
> </footer>
> ```

**Step 3 — Loading/empty states final check**

Do one more full click-through of the site as a class, confirming every page has a proper title, no broken images, no leftover "Lorem ipsum" placeholder text, and consistent button styling everywhere.

---

### Part E: README and project documentation (30 minutes)

Each student writes a `README.md` file (a plain markdown text file, conventionally placed at the root of a project — GitHub automatically displays its contents on a repository's homepage) covering:
- What the project is and what it does
- Setup instructions (the exact commands from Session 1 — a great chance to confirm you genuinely understand every step, since you're now explaining it to someone else)
- A list of features built (list view, pagination, image upload, auth, etc.)
- 2-3 screenshots

Create this file at the very root of your project (same New File method from Session 1 — right-click in the VS Code Explorer sidebar → New File → type `README.md`). This README doubles as your outline for Session 21's presentation rehearsal.

✅ **CHECKPOINT:** After pushing (below), visit your repository's page at `https://github.com/YOUR-USERNAME/djangoblog` — GitHub automatically detects `README.md` and renders it directly on the page, formatted, as the first thing anyone sees. This is also a good moment to scroll through your whole repository on GitHub and confirm your entire project history is there — every commit message you've written since Session 1 tells the story of how this app was built, session by session.

**End-of-session commit & push to GitHub:**

> 💻 **TYPE THIS** (in VS Code's integrated terminal — or use the Source Control panel, both explained in Session 1)
> ```
> git add .
> git commit -m "Production settings, WhiteNoise static files, custom error pages, README"
> git push
> ```

---

---
*Full code for this session is in [`solution/`](./solution/).*