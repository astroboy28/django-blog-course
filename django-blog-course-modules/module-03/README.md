# Module 03 — September 4 (3 hours)

**Part of:** MTV, URL, View, Template

[⬅ Back to course overview](../README.md)

---

## Session 3 · September 4 (3 hours)

### Part A: One shared layout for the whole site (60 minutes)

🔍 **WHAT THIS MEANS: Template inheritance**

Right now, `home.html` and `about.html` are two totally separate HTML files with no shared navbar, no shared styling. Imagine if every single page of a real website needed you to copy-paste the same header and footer HTML into every file — if you ever wanted to change your site's logo, you'd have to edit hundreds of files. Instead, Django lets us build ONE "base" template containing the shared skeleton (navbar, page structure, CSS links), with a "hole" in the middle that each individual page fills in differently. This is called **template inheritance**.

**Step 1 — Build the base template**

Create `blog/templates/blog/base.html`:

> 📄 **CODE** — `blog/templates/blog/base.html`
> ```html
> <!DOCTYPE html>
> <html lang="en">
> <head>
>   <meta charset="UTF-8">
>   <title>{% block title %}DjangoBlog{% endblock %}</title>
>   <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
> </head>
> <body>
>   <nav class="navbar navbar-dark bg-dark px-3">
>     <a class="navbar-brand" href="{% url 'home' %}">DjangoBlog</a>
>   </nav>
>   <div class="container mt-4">
>     {% block content %}{% endblock %}
>   </div>
> </body>
> </html>
> ```

🔍 **WHAT THIS MEANS, piece by piece**

- `<!DOCTYPE html>` — tells the browser "this is a modern HTML document." Every HTML page starts with this; it's boilerplate you don't need to memorize the reasoning behind, just always include it.
- `<link href="...bootstrap...">` — this loads **Bootstrap**, a free, pre-written CSS library that makes things look decent (rounded buttons, spacing, colors) without us writing custom design code from scratch. We're borrowing someone else's styling toolkit, the same way we borrowed Django's code toolkit.
- `{% block title %}DjangoBlog{% endblock %}` — this is a **template tag**, different from the `{{ }}` variable syntax you saw in Session 2. `{% block NAME %}...{% endblock %}` marks a "hole" named `title` that child pages are ALLOWED to fill in with something different. If a child page doesn't fill it in, `DjangoBlog` (the text in between) is used as the default.
- `<nav>...</nav>` — this is our navbar, shared by every page, since it's OUTSIDE any block — meaning child pages can't touch it, it always shows exactly like this.
- `{% url 'home' %}` — remember the `name="home"` we gave our URL back in Session 2? This tag means "insert whatever address currently points to the view named `home`." Why not just type `href="/"` directly? Because if we ever change our URL structure later (e.g., decide the homepage should live at `/blog/` instead), every single `{% url 'home' %}` tag across our entire site automatically updates itself — but a hardcoded `href="/"` would silently break. This is a habit professional Django developers always follow.
- `{% block content %}{% endblock %}` — the main "hole" where each page's unique content will go. No default text this time, so it's just an empty hole.

**Step 2 — Make `home.html` and `about.html` fill that hole instead of being full pages themselves**

Replace `blog/templates/blog/home.html`:

> 📄 **CODE** — `blog/templates/blog/home.html`
> ```html
> {% extends "blog/base.html" %}
> {% block title %}Home{% endblock %}
> {% block content %}
>   <h1>Welcome to DjangoBlog</h1>
>   <p>This page will soon show a list of blog posts.</p>
> {% endblock %}
> ```

🔍 **WHAT THIS MEANS:** `{% extends "blog/base.html" %}` MUST be the very first line of the file. It tells Django "this page is not a full standalone HTML page — go get `base.html`, and plug my content into its holes." Then `{% block title %}Home{% endblock %}` fills the `title` hole with "Home" (so the browser tab will now say "Home" instead of the default "DjangoBlog"), and `{% block content %}...{% endblock %}` fills the main hole with our actual page content.

Do the same for `about.html`:

> 📄 **CODE** — `blog/templates/blog/about.html`
> ```html
> {% extends "blog/base.html" %}
> {% block title %}About{% endblock %}
> {% block content %}
>   <h1>About {{ team }}</h1>
>   <p>This is a Django template. Variables use double curly braces.</p>
> {% endblock %}
> ```

Refresh both pages in your browser.

✅ **CHECKPOINT:** Both pages should now show a dark navbar at the top saying "DjangoBlog," and everything should look slightly nicer thanks to Bootstrap's default fonts/spacing. Click the "DjangoBlog" text in the navbar — since it uses `{% url 'home' %}`, it should take you back to the homepage.

---

### Part B: Our own custom CSS file (60 minutes)

🔍 **WHAT THIS MEANS: Static files**

"Static files" means files that don't change based on data — CSS (styling), JavaScript, and images that are the same for every visitor. Bootstrap's CSS came from the internet (a CDN link), but we can ALSO write our own custom CSS file and store it as part of our own project. Django calls these "static files" and needs to be told exactly where to find them.

**Step 1 — Tell Django where our static files will live**

Open `config/settings.py` and scroll to the very bottom. You'll see one line already there: `STATIC_URL = 'static/'`. Add one more line right after it:

> 📄 **CODE** — `config/settings.py`
> ```python
> STATIC_URL = 'static/'
> STATICFILES_DIRS = [BASE_DIR / "blog" / "static"]
> ```

🔍 **WHAT THIS MEANS:** `STATIC_URL` is the web address prefix used when linking to static files (you'll see it below). `STATICFILES_DIRS` tells Django "also look inside this folder on my hard drive for static files." `BASE_DIR` is a variable Django already defined near the top of `settings.py` — it represents the full path to your project's root folder, so we don't have to type out something like `C:\Users\yourname\djangoblog` by hand.

**Step 2 — Create the actual CSS file**

Create the folder structure `blog/static/blog/css/` (three nested new folders — same "app name repeated" pattern as templates, for the same collision-avoiding reason), then inside `css`, create `style.css`:

> 📄 **CODE** — `blog/static/blog/css/style.css`
> ```css
> body {
>   background-color: #f8f9fa;
> }
>
> .navbar-brand {
>   font-weight: bold;
>   letter-spacing: 0.5px;
> }
> ```

🔍 **WHAT THIS MEANS:** This is plain CSS. `body { background-color: #f8f9fa; }` means "give the entire page's background a very light gray color." `#f8f9fa` is a hex color code — don't worry about memorizing hex codes, we'll mostly copy-paste colors during this course.

**Step 3 — Load it inside `base.html`**

Edit `blog/templates/blog/base.html`, adding two lines inside `<head>`:

> 📄 **CODE** — `blog/templates/blog/base.html` (only the `<head>` section shown)
> ```html
> <head>
>   <meta charset="UTF-8">
>   <title>{% block title %}DjangoBlog{% endblock %}</title>
>   <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/css/bootstrap.min.css" rel="stylesheet">
>   {% load static %}
>   <link rel="stylesheet" href="{% static 'blog/css/style.css' %}">
> </head>
> ```

🔍 **WHAT THIS MEANS:** `{% load static %}` must appear before you can use the `{% static %}` tag — it "unlocks" that tag for this file. `{% static 'blog/css/style.css' %}` outputs the correct full web address for our CSS file, using the folder structure we just built.

Refresh your browser and confirm the background is now light gray, not white. Open DevTools → Network tab, reload, and find `style.css` in the list of loaded files with a 200 status — proof your custom static file loaded successfully as its own HTTP response, just like the whole-page response we discussed in Session 1.

> ⚠️ **COMMON MISTAKES**
> - Background stays white — hard-refresh your browser (Ctrl+Shift+R or Cmd+Shift+R) to bypass the browser's cache, since browsers aggressively remember old CSS.
> - `django.template.exceptions.TemplateSyntaxError` mentioning `static` — you forgot the `{% load static %}` line, or put it after the `{% static %}` tag instead of before.

---

### Part C: Independent practice — build a Contact page (30 minutes)

Now you'll repeat the entire View → URL → Template pattern completely on your own, without code shown to you, to prove you understand the chain end to end.

**Your task:**
1. Add a new view function called `contact` in `blog/views.py` that renders a template.
2. Add a new URL pattern in `blog/urls.py` for the address `contact/`, named `"contact"`.
3. Create `blog/templates/blog/contact.html` that extends `base.html` and shows a heading "Contact Us" plus a fake email address.
4. Add a link to this new page in the navbar inside `base.html`, using the `{% url %}` tag.

The instructor will walk around and help anyone stuck. If you finish early, try adding a second static CSS rule of your own (e.g., changing the navbar's background color).

**End-of-session commit & push to GitHub:**

> 💻 **TYPE THIS** (in VS Code's integrated terminal — or use the Source Control panel, both explained in Session 1)
> ```
> git add .
> git commit -m "Add base template, static CSS, and contact page"
> git push
> ```

---

---
*Full code for this session is in [`solution/`](./solution/).*