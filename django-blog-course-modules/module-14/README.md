# Module 14 — October 6 (3 hours)

**Part of:** User Registration, Login/Logout, Per-User Data Management

[⬅ Back to course overview](../README.md)

---

## Session 14 · October 6 (3 hours)

### Part A: What's already been running quietly this whole time (30 minutes)

🔍 **WHAT THIS MEANS: django.contrib.auth**

Look back at Session 1's `INSTALLED_APPS` list — `'django.contrib.auth'` has been sitting in there since the very first day, and every `migrate` we've run since Session 4 has been quietly creating login-related database tables (`auth_user`, and others) in the background. Today, we finally USE that system.

🔍 **WHAT THIS MEANS: Sessions and cookies (a quick, essential concept)**

HTTP, as we learned in Session 1, is fundamentally "stateless" — each request is handled independently, with no built-in memory of who you are between one request and the next. So how does a website "remember" you're logged in as you click from page to page? The answer: when you log in, Django creates a **session** (a little bit of data stored on the SERVER, tied to a random ID) and sends your browser a **cookie** (a small piece of data your browser stores and automatically re-sends with every future request) containing just that session ID. Every request after that, Django looks up the cookie's session ID and knows who you are. You don't need to write any of this yourself — Django's built-in auth system already handles it entirely.

---

### Part B: User registration (70 minutes)

**Step 1 — Build a registration form**

Django provides a ready-made form for creating new user accounts — we'll use it as a base and extend it slightly.

> 📄 **CODE** — `blog/forms.py` (add these, at the top and as a new class)
> ```python
> from django.contrib.auth.forms import UserCreationForm
> from django.contrib.auth.models import User
>
> class RegisterForm(UserCreationForm):
>     email = forms.EmailField(required=True)
>
>     class Meta:
>         model = User
>         fields = ["username", "email", "password1", "password2"]
> ```

🔍 **WHAT THIS MEANS, line by line**

- `from django.contrib.auth.forms import UserCreationForm` — Django's built-in form that already knows how to safely create a new user account, including automatically HASHING the password (🔍 **WHAT THIS MEANS: hashing** — passwords are never stored as plain readable text in the database; they're run through a one-way mathematical scrambling function. Even Django itself can't "unscramble" a password back to its original text — it can only check if a NEWLY typed password, when scrambled the same way, matches what's stored. This is standard, essential security practice).
- `from django.contrib.auth.models import User` — Django's built-in `User` model (already created for us, no need to write our own).
- `class RegisterForm(UserCreationForm):` — we're EXTENDING Django's existing form, not writing one entirely from scratch. This means we automatically inherit password-confirmation logic, password-strength checks, and username-uniqueness checks for free.
- `email = forms.EmailField(required=True)` — `UserCreationForm` normally doesn't require an email by default; we're adding our own extra required field on top.
- `fields = ["username", "email", "password1", "password2"]` — note there are TWO password fields: `password1` (type your password) and `password2` (type it again, to confirm) — this "type it twice" pattern is standard and handled automatically by `UserCreationForm`.

**Step 2 — Build the registration view**

> 📄 **CODE** — `blog/views.py` (add these)
> ```python
> from django.contrib.auth import login
> from django.views.generic.edit import CreateView
> from .forms import PostForm, RegisterForm
>
> class RegisterView(CreateView):
>     form_class = RegisterForm
>     template_name = "blog/register.html"
>     success_url = "/"
>
>     def form_valid(self, form):
>         response = super().form_valid(form)
>         login(self.request, self.object)
>         return response
> ```

🔍 **WHAT THIS MEANS, line by line**

- `class RegisterView(CreateView):` — yes, the SAME generic `CreateView` we used for creating blog posts back in Session 10! `CreateView` is generic enough to handle "creating" any kind of object, not just our `Post` model.
- `def form_valid(self, form):` — another method-overriding pattern (same idea as `save()` and `clean()` from earlier sessions). `CreateView` normally calls this method automatically the moment a form passes validation, and its default job is simply to save the object and redirect. We're extending that default behavior with one extra step.
- `response = super().form_valid(form)` — first, let the ORIGINAL behavior happen: save the new `User` account (this is when `self.object` becomes available, holding the newly created user).
- `login(self.request, self.object)` — Django's `login()` function, imported at the top, actually starts a session for this user right now, in code, meaning they're automatically logged in immediately after registering — no need to separately visit a login page right after signing up.
- `return response` — hand back the redirect that was already prepared.

**Step 3 — Build the registration template**

> 📄 **CODE** — `blog/templates/blog/register.html`
> ```html
> {% extends "blog/base.html" %}
> {% block title %}Register{% endblock %}
> {% block content %}
> <h1>Create an account</h1>
> <form method="post">
>   {% csrf_token %}
>   {{ form.as_p }}
>   <button type="submit" class="btn btn-primary">Register</button>
> </form>
> {% endblock %}
> ```

🔍 **WHAT THIS MEANS:** We're using the simpler `.as_p` rendering here (not the fully manual loop from Session 11) to keep this session focused on auth concepts rather than repeating form-styling work — feel free to upgrade it to the manual style later during Session 17's polish pass, following the exact same pattern as `post_form.html`.

**Step 4 — Add the URL**

> 📄 **CODE** — `blog/urls.py`
> ```python
> from .views import (
>     PostListView, PostDetailView, PostCreateView,
>     PostUpdateView, PostDeleteView, RegisterView, about, contact
> )
>
> urlpatterns = [
>     path("", PostListView.as_view(), name="home"),
>     path("register/", RegisterView.as_view(), name="register"),
>     path("posts/new/", PostCreateView.as_view(), name="post_create"),
>     path("posts/<slug:slug>/edit/", PostUpdateView.as_view(), name="post_edit"),
>     path("posts/<slug:slug>/delete/", PostDeleteView.as_view(), name="post_delete"),
>     path("posts/<slug:slug>/", PostDetailView.as_view(), name="post_detail"),
>     path("about/", about, name="about"),
>     path("contact/", contact, name="contact"),
> ]
> ```

Visit `/register/`, create a test account.

---

### Part C: Login and logout, using Django's built-in views (60 minutes)

🔍 **WHAT THIS MEANS: We don't even need to write our own login logic**

Unlike registration (which needed a small custom touch), logging in and out is such a universal need that Django provides ready-made, fully working CBVs for both — we mostly just need to point URLs at them and supply our own template.

**Step 1 — Add login/logout URLs**

> 📄 **CODE** — `config/urls.py`
> ```python
> from django.contrib import admin
> from django.urls import path, include
> from django.conf import settings
> from django.conf.urls.static import static
> from django.contrib.auth import views as auth_views
> import debug_toolbar
>
> urlpatterns = [
>     path("admin/", admin.site.urls),
>     path("login/", auth_views.LoginView.as_view(template_name="blog/login.html"), name="login"),
>     path("logout/", auth_views.LogoutView.as_view(next_page="home"), name="logout"),
>     path("", include("blog.urls")),
>     path("__debug__/", include(debug_toolbar.urls)),
> ]
>
> if settings.DEBUG:
>     urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
> ```

🔍 **WHAT THIS MEANS:**
- `auth_views.LoginView.as_view(template_name="blog/login.html")` — Django's built-in login view. We only need to tell it which template to use for the login FORM (it already fully knows how to check the username/password and start a session).
- `auth_views.LogoutView.as_view(next_page="home")` — Django's built-in logout view. `next_page="home"` tells it where to redirect afterward. Notice logout needs NO template at all — it doesn't show a page, it just ends the session and redirects immediately.

**Step 2 — Build the login template**

> 📄 **CODE** — `blog/templates/blog/login.html`
> ```html
> {% extends "blog/base.html" %}
> {% block title %}Login{% endblock %}
> {% block content %}
> <h1>Login</h1>
> <form method="post">
>   {% csrf_token %}
>   {{ form.as_p }}
>   <button type="submit" class="btn btn-primary">Log in</button>
> </form>
> {% endblock %}
> ```

**Step 3 — Tell Django where to redirect after login/logout by default**

> 📄 **CODE** — `config/settings.py`
> ```python
> LOGIN_REDIRECT_URL = "home"
> LOGOUT_REDIRECT_URL = "home"
> ```

**Step 4 — Show login state in the navbar**

🔍 **WHAT THIS MEANS: `request.user`**

Every single template automatically has access to a variable called `request.user`, representing whoever is currently making the request. If nobody is logged in, `request.user.is_authenticated` is `False` (Django still gives you a special "anonymous user" object rather than `None`, which is why we can always safely check `.is_authenticated` without errors).

> 📄 **CODE** — update `<nav>` in `blog/templates/blog/base.html`
> ```html
> <nav class="navbar navbar-dark bg-dark px-3">
>   <a class="navbar-brand" href="{% url 'home' %}">DjangoBlog</a>
>   <div>
>     <a class="btn btn-outline-light btn-sm" href="{% url 'post_create' %}">New Post</a>
>     {% if request.user.is_authenticated %}
>       <span class="text-white ms-2">Hi, {{ request.user.username }}</span>
>       <a class="btn btn-outline-light btn-sm" href="{% url 'logout' %}">Logout</a>
>     {% else %}
>       <a class="btn btn-outline-light btn-sm" href="{% url 'login' %}">Login</a>
>       <a class="btn btn-outline-light btn-sm" href="{% url 'register' %}">Register</a>
>     {% endif %}
>   </div>
> </nav>
> ```

✅ **CHECKPOINT:** Log in with your test account — navbar should now greet you by username and show "Logout" instead of "Login"/"Register." Click Logout — navbar should flip back.

**End-of-session commit & push to GitHub:**

> 💻 **TYPE THIS** (in VS Code's integrated terminal — or use the Source Control panel, both explained in Session 1)
> ```
> git add .
> git commit -m "Add registration, login, and logout"
> git push
> ```

---

---
*Full code for this session is in [`solution/`](./solution/).*