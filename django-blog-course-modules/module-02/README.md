# Module 02 — September 3 (3 hours)

**Part of:** MTV, URL, View, Template

[⬅ Back to course overview](../README.md)

---

## Session 2 · September 3 (3 hours)

### Part A: The MTV pattern, explained slowly (30 minutes)

🔍 **WHAT THIS MEANS: MTV (Model-Template-View)**

Django organizes every feature into three jobs. Let's use a real analogy: **a restaurant, again.**

- **Model** = the pantry/inventory (the data). "We have 12 tomatoes, 3 loaves of bread." In Django, this is Python code that describes what's stored in the database. We build our first Model in Session 4.
- **Template** = the plate the food is served on (the presentation). It's just HTML with a few blanks that get filled in — no complex logic. We start these today.
- **View** = the chef (the logic). The chef looks at what was ordered, checks the pantry (Model), decides what to cook, and puts it on a plate (Template) to send out. In Django, a "view" is a Python function or class that receives the request and decides what response to send back. We also start these today.

One more piece ties it together:

- **URLconf (urls.py)** = the host/hostess at the front desk. When a request comes in for a specific web address (like `/about/`), the URLconf's job is simply to say "oh, that address belongs to THIS view — go talk to them."

🔍 **WHAT THIS MEANS: The full request lifecycle, step by step**

1. Browser sends a request for `http://127.0.0.1:8000/about/`
2. Django looks at `urls.py` — "does any pattern match `/about/`?"
3. It finds a match and calls the matching **view** function
4. The view function runs Python code, maybe asks the **Model** for data
5. The view hands data to a **Template**, which fills in the HTML
6. Django sends that finished HTML back to the browser as the **response**

We are going to build this exact chain by hand, right now, so it stops being an abstract diagram and becomes something you've actually typed.

---

### Part B: Building your first View and URL (90 minutes)

**Step 1 — Write a view function**

Open `blog/views.py` in VS Code. Django already created this file for you (mostly empty). Replace its contents with:

> 📄 **CODE** — `blog/views.py`
> ```python
> from django.http import HttpResponse
> from django.shortcuts import render
>
> def home(request):
>     return HttpResponse("<h1>Welcome to DjangoBlog</h1>")
>
> def about(request):
>     return render(request, "blog/about.html", {"team": "DjangoBlog Team"})
> ```

🔍 **WHAT THIS MEANS, line by line**

- `from django.http import HttpResponse` — this line "imports" (borrows) a tool called `HttpResponse` from Django's toolbox. `HttpResponse` is the simplest way to manually build a response.
- `def home(request):` — this defines a function named `home`. In Django, **every view function must accept one parameter called `request`** — this is the object containing everything about the incoming HTTP request (what URL was visited, who's logged in, what data was submitted, etc). You don't create `request` yourself; Django hands it to your function automatically.
- `return HttpResponse("<h1>Welcome to DjangoBlog</h1>")` — this says "send back a response whose entire body is this one line of raw HTML." `<h1>` is an HTML tag meaning "big heading text."
- `def about(request):` — a second view function, for a second page.
- `return render(request, "blog/about.html", {"team": "DjangoBlog Team"})` — `render()` is a Django shortcut meaning "take this HTML template file, fill in any blanks using the dictionary I'm providing, and send the result back as the response." The dictionary `{"team": "DjangoBlog Team"}` is how we pass data from the view into the template — we'll see it appear inside the HTML file in a moment.

**Step 2 — Connect URLs to these views**

Right now, Django has no idea that `/about/` should trigger the `about` function. We have to tell it, using a file called `urls.py`.

Create a new file: `blog/urls.py` (right-click the `blog` folder in VS Code → New File):

> 📄 **CODE** — `blog/urls.py`
> ```python
> from django.urls import path
> from . import views
>
> urlpatterns = [
>     path("", views.home, name="home"),
>     path("about/", views.about, name="about"),
> ]
> ```

🔍 **WHAT THIS MEANS, line by line**

- `from django.urls import path` — borrows the `path()` tool, which defines one URL pattern.
- `from . import views` — the single dot means "from this same folder," so this imports the `views.py` file we just wrote, giving us access to `views.home` and `views.about`.
- `urlpatterns = [...]` — Django specifically looks for a list variable with exactly this name. It's a checklist of URL patterns, checked top to bottom.
- `path("", views.home, name="home")` — an empty string `""` means "the homepage itself" (like `127.0.0.1:8000/` with nothing after the slash). When someone visits it, call `views.home`. The `name="home"` gives this URL a nickname we can refer to elsewhere in our code instead of retyping the address (you'll see why this matters in Session 3).
- `path("about/", views.about, name="about")` — when someone visits `127.0.0.1:8000/about/`, call `views.about`.

**Step 3 — Plug our app's URLs into the main project**

Our `blog/urls.py` file exists, but the main project doesn't know to check it yet. Open `config/urls.py` (this one was auto-created in Session 1):

> 📄 **CODE** — `config/urls.py`
> ```python
> from django.contrib import admin
> from django.urls import path, include
>
> urlpatterns = [
>     path("admin/", admin.site.urls),
>     path("", include("blog.urls")),
> ]
> ```

🔍 **WHAT THIS MEANS:** `include("blog.urls")` means "for any address, go check the checklist inside `blog/urls.py` too." Think of `config/urls.py` as the building directory in a lobby, and `include()` as it pointing you toward a specific floor's own directory.

**Step 4 — Run the server and test it**

> 💻 **TYPE THIS**
> ```
> python manage.py runserver
> ```

Visit `http://127.0.0.1:8000/` — you should see "Welcome to DjangoBlog" as a big heading (no more rocket ship — you've officially replaced Django's default page with your own view!).

Now visit `http://127.0.0.1:8000/about/` — this will show an error, because we haven't created the `about.html` template file yet. That's expected — let's fix it now.

> ⚠️ **COMMON MISTAKES**
> - `TemplateDoesNotExist` error — totally normal at this exact point, we fix it in the next step.
> - If `/` doesn't show "Welcome to DjangoBlog," double-check you saved `views.py`, `blog/urls.py`, AND `config/urls.py` — a common beginner mistake is editing a file but forgetting to hit Ctrl+S / Cmd+S to save.

---

### Part C: Your first Template (60 minutes)

🔍 **WHAT THIS MEANS: Where templates live**

Django looks for template files inside a very specific folder structure: `<app_name>/templates/<app_name>/<filename>.html`. Yes, `blog` appears twice — this feels redundant, but it prevents a real problem: if you later have TWO apps that both have a file named `about.html`, Django wouldn't know which one you meant without this app-name folder acting as a label.

**Step 1 — Create the folders**

In VS Code, inside your `blog` folder, create a new folder called `templates`, and inside THAT, another new folder called `blog`. Your path should look like: `blog/templates/blog/`

**Step 2 — Create the template file**

Inside `blog/templates/blog/`, create a new file called `about.html`:

> 📄 **CODE** — `blog/templates/blog/about.html`
> ```html
> <h1>About {{ team }}</h1>
> <p>This is a Django template. Variables use double curly braces.</p>
> ```

🔍 **WHAT THIS MEANS:** `{{ team }}` is a **template variable**. Remember the dictionary we passed in `views.py`? — `{"team": "DjangoBlog Team"}`. Django takes the value tied to the key `"team"` and drops it right into the HTML wherever it sees `{{ team }}`. So the browser will actually receive: `<h1>About DjangoBlog Team</h1>`. This "fill-in-the-blank" behavior is the entire point of templates.

**Step 3 — Test again**

Refresh `http://127.0.0.1:8000/about/` in your browser.

✅ **CHECKPOINT:** You should see "About DjangoBlog Team" as a heading, followed by the paragraph. If the word "DjangoBlog Team" doesn't appear (you just see literal `{{ team }}` text), you likely typed single braces `{ team }` instead of double `{{ team }}` — a very common typo.

**Step 4 — Update `home` to use a template too**

Real Django apps almost never use plain `HttpResponse` like we did for `home` — we only did that once, to show you the "manual" way exists. Let's convert it to match `about`.

Create `blog/templates/blog/home.html`:

> 📄 **CODE** — `blog/templates/blog/home.html`
> ```html
> <h1>Welcome to DjangoBlog</h1>
> <p>This page will soon show a list of blog posts.</p>
> ```

Update `blog/views.py`:

> 📄 **CODE** — `blog/views.py`
> ```python
> from django.shortcuts import render
>
> def home(request):
>     return render(request, "blog/home.html")
>
> def about(request):
>     return render(request, "blog/about.html", {"team": "DjangoBlog Team"})
> ```

🔍 **WHAT THIS MEANS:** Notice we no longer need `HttpResponse` at all, so we removed that import line. `home` now doesn't pass a dictionary as a third argument because it has no variables to fill in yet — that's fine, the dictionary argument is optional.

Refresh `http://127.0.0.1:8000/` to confirm it still works, now via a template file instead of a hardcoded string.

**End-of-session commit & push to GitHub:**

> 💻 **TYPE THIS** (in VS Code's integrated terminal — or use the Source Control panel, both explained in Session 1)
> ```
> git add .
> git commit -m "Add home and about pages using views, urls, and templates"
> git push
> ```

---

---
*Full code for this session is in [`solution/`](./solution/).*