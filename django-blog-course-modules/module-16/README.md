# Module 16 — October 13 (3 hours)

**Part of:** User Registration, Login/Logout, Per-User Data Management

[⬅ Back to course overview](../README.md)

---

## Session 16 · October 13 (3 hours)

### Part A: A custom 403 error page (30 minutes)

🔍 **WHAT THIS MEANS: Why not just leave Django's default 403 page?**

Django's built-in 403 page is plain and technical-looking — fine for development, but not something we'd want a real visitor to see. Let's replace it with one that matches our site's design.

**Step 1 — Write a small view for it**

> 📄 **CODE** — `blog/views.py` (add this simple function)
> ```python
> def custom_403(request, exception=None):
>     return render(request, "blog/403.html", status=403)
> ```

🔍 **WHAT THIS MEANS:** `status=403` explicitly tells `render()` to send back the response with a 403 status code (rather than the default 200), even though we're using an otherwise-normal template — the HTTP status code and the HTML content are two separate things that both need to be set correctly.

**Step 2 — Register it as Django's official error handler**

> 📄 **CODE** — `config/urls.py` (add near the top, after imports)
> ```python
> handler403 = "blog.views.custom_403"
> ```

🔍 **WHAT THIS MEANS:** `handler403` is a special variable name Django specifically looks for in your ROOT `urls.py` file (not `blog/urls.py` — must be `config/urls.py`) — when Django needs to show a 403 error ANYWHERE in the whole project, it automatically uses whatever view this points to.

**Step 3 — Build the template**

> 📄 **CODE** — `blog/templates/blog/403.html`
> ```html
> {% extends "blog/base.html" %}
> {% block title %}Access Denied{% endblock %}
> {% block content %}
> <h1>403 — Access Denied</h1>
> <p>You don't have permission to do that.</p>
> <a href="{% url 'home' %}" class="btn btn-primary">Go Home</a>
> {% endblock %}
> ```

> ⚠️ **COMMON MISTAKES:** Custom error handlers like `handler403` only actually activate when `DEBUG = False` in settings — while developing locally with `DEBUG = True` (our current setting), Django shows its own detailed DEBUG error page instead, on purpose, to help you fix bugs. To actually SEE your custom 403 page right now for testing, temporarily set `DEBUG = False` AND add `ALLOWED_HOSTS = ["127.0.0.1", "localhost"]` to `settings.py`, test it, then set `DEBUG` back to `True` afterward for the rest of the course (we'll properly handle this DEBUG setting for real in Session 20).

---

### Part B: Flash messages for better feedback (45 minutes)

🔍 **WHAT THIS MEANS: Django's messages framework**

Right now, after creating or deleting a post, the user just lands on a new page with no confirmation anything actually happened. Django's built-in **messages framework** lets our views attach a short, one-time notification ("Post published successfully!") that displays once and then disappears — you may recognize this pattern from countless real websites ("Item added to cart," "Settings saved," etc).

**Step 1 — Style message categories**

> 📄 **CODE** — `config/settings.py` (add near the bottom)
> ```python
> from django.contrib.messages import constants as messages
> MESSAGE_TAGS = {messages.ERROR: "danger"}
> ```

🔍 **WHAT THIS MEANS:** Django's messages come in categories like `success`, `error`, `info`, `warning`. We're mapping `error` to Bootstrap's CSS class name `danger` (Bootstrap doesn't have a class literally called "error"), so our styling lines up correctly.

**Step 2 — Display messages in the base template**

> 📄 **CODE** — `blog/templates/blog/base.html` (add right after the opening `<body>` tag, before the navbar or right after — either works, just be consistent)
> ```html
> {% if messages %}
>   <div class="container mt-3">
>     {% for message in messages %}
>       <div class="alert alert-{{ message.tags }}">{{ message }}</div>
>     {% endfor %}
>   </div>
> {% endif %}
> ```

🔍 **WHAT THIS MEANS:** `messages` is another automatically-available template variable (like `request.user`), thanks to `django.contrib.messages` already being in `INSTALLED_APPS` since Session 1. `{{ message.tags }}` outputs the category name (`success`, `danger`, etc.) directly as a Bootstrap alert class — `alert-success` shows green, `alert-danger` shows red, and so on.

**Step 3 — Actually send a message from our view**

> 📄 **CODE** — `blog/views.py` (update `PostCreateView`'s `form_valid`)
> ```python
> from django.contrib import messages
>
> class PostCreateView(LoginRequiredMixin, CreateView):
>     model = Post
>     form_class = PostForm
>     template_name = "blog/post_form.html"
>     login_url = "login"
>
>     def form_valid(self, form):
>         form.instance.author = self.request.user
>         messages.success(self.request, "Post published successfully!")
>         return super().form_valid(form)
>
>     def get_success_url(self):
>         return reverse_lazy("post_detail", kwargs={"slug": self.object.slug})
> ```

🔍 **WHAT THIS MEANS:** `messages.success(self.request, "...")` queues up this text to display, tagged as a "success" message, the NEXT time any page renders — which happens to be right after the redirect to the post's detail page. Try adding similar `messages.success(...)` calls to `PostUpdateView` and inside `PostDeleteView`'s flow as extra practice (for `DeleteView`, you can override a method called `form_valid` there too, the same pattern).

Test it: create a new post, confirm a green success banner appears on the resulting detail page.

---

### Part C: Password reset flow (60 minutes)

🔍 **WHAT THIS MEANS: Why this matters even for a small class project**

Users forget passwords constantly — a real site needs a way for them to securely reset it without contacting an admin. Django provides FOUR built-in views that work together as one flow. We'll wire them up using the SAME pattern as login/logout in Session 14 (mostly just templates, since Django handles the actual logic).

**Step 1 — Set up a fake "email" system for local development**

🔍 **WHAT THIS MEANS:** Password reset normally works by emailing the user a special secure link. We don't have real email sending configured (that's a more advanced deployment topic), so for local development, we'll tell Django to just PRINT the "email" content directly into our terminal instead — perfectly fine for learning and testing the flow.

> 📄 **CODE** — `config/settings.py`
> ```python
> EMAIL_BACKEND = "django.core.mail.backends.console.EmailBackend"
> ```

**Step 2 — Add all four URLs**

> 📄 **CODE** — `config/urls.py` (add alongside the existing login/logout paths)
> ```python
> urlpatterns += [
>     path("password-reset/", auth_views.PasswordResetView.as_view(template_name="blog/password_reset.html"), name="password_reset"),
>     path("password-reset/done/", auth_views.PasswordResetDoneView.as_view(template_name="blog/password_reset_done.html"), name="password_reset_done"),
>     path("reset/<uidb64>/<token>/", auth_views.PasswordResetConfirmView.as_view(template_name="blog/password_reset_confirm.html"), name="password_reset_confirm"),
>     path("reset/done/", auth_views.PasswordResetCompleteView.as_view(template_name="blog/password_reset_complete.html"), name="password_reset_complete"),
> ]
> ```

🔍 **WHAT THIS MEANS, the four-step flow explained**

1. **PasswordResetView** — shows a form asking for your email, and "sends" the reset link (prints to our terminal, for now).
2. **PasswordResetDoneView** — a simple "check your email" confirmation page.
3. **PasswordResetConfirmView** — the page the user lands on AFTER clicking the link in their email — lets them type a brand-new password. `<uidb64>` and `<token>` in the URL are automatically-generated secure identifiers Django embeds in the reset link, ensuring only someone with the exact real link (not a random guesser) can reach this page.
4. **PasswordResetCompleteView** — a final "your password has been changed" success page.

**Step 3 — Build the four small templates**

> 📄 **CODE** — `blog/templates/blog/password_reset.html`
> ```html
> {% extends "blog/base.html" %}
> {% block content %}
> <h1>Reset your password</h1>
> <form method="post">
>   {% csrf_token %}
>   {{ form.as_p }}
>   <button type="submit" class="btn btn-primary">Send reset link</button>
> </form>
> {% endblock %}
> ```

> 📄 **CODE** — `blog/templates/blog/password_reset_done.html`
> ```html
> {% extends "blog/base.html" %}
> {% block content %}
> <h1>Check your email</h1>
> <p>We've sent instructions to reset your password (check your terminal for the local test link).</p>
> {% endblock %}
> ```

> 📄 **CODE** — `blog/templates/blog/password_reset_confirm.html`
> ```html
> {% extends "blog/base.html" %}
> {% block content %}
> <h1>Set a new password</h1>
> <form method="post">
>   {% csrf_token %}
>   {{ form.as_p }}
>   <button type="submit" class="btn btn-primary">Change password</button>
> </form>
> {% endblock %}
> ```

> 📄 **CODE** — `blog/templates/blog/password_reset_complete.html`
> ```html
> {% extends "blog/base.html" %}
> {% block content %}
> <h1>Password changed!</h1>
> <a href="{% url 'login' %}" class="btn btn-primary">Log in</a>
> {% endblock %}
> ```

**Step 4 — Test the whole flow**

Log out. Visit `/password-reset/`, type your test account's email. Check your TERMINAL (where `runserver` is running) — you'll see the full "email" printed as plain text, including a real clickable-looking link like `http://127.0.0.1:8000/reset/Mg/abc123-token/`. Copy that link into your browser, set a new password, and confirm you can log in with it afterward.

---

### Part D: Fixing draft visibility properly (45 minutes)

🔍 **WHAT THIS MEANS: Closing the gap flagged at the end of Session 15**

Remember our checklist note last session — drafts were correctly hidden from the PUBLIC homepage already (since `PostListView.get_queryset` already filters `status="published"`, all the way back from Session 9!). But there's a subtler bug: what if someone tries to visit a DRAFT post's detail page directly, by guessing or copy-pasting its URL? Let's check and fix `PostDetailView` too.

> 📄 **CODE** — `blog/views.py` (update `PostDetailView`)
> ```python
> class PostDetailView(DetailView):
>     model = Post
>     template_name = "blog/post_detail.html"
>     context_object_name = "post"
>
>     def get_queryset(self):
>         post = Post.objects.filter(status="published")
>         if self.request.user.is_authenticated:
>             post = Post.objects.filter(
>                 models.Q(status="published") | models.Q(author=self.request.user)
>             )
>         return post
> ```

🔍 **WHAT THIS MEANS:** 🔍 **WHAT THIS MEANS: Q objects.** Normally, chaining `.filter()` calls or listing multiple conditions in one `.filter()` call means "ALL of these must be true" (an AND). Sometimes we need "EITHER of these can be true" (an OR) instead — that's what `Q` objects are for. Here: "show this post if it's published, OR (regardless of published status) if I happen to be its author" — so authors can always preview their own drafts by visiting the direct link, but nobody else can. Don't forget to add `from django.db import models` at the top of `views.py` if it's not already imported (it should already be there from earlier `Post`-related code, but double check).

Test: create a draft post, copy its detail URL, log out, and confirm visiting it now gives a 404 (since it doesn't match either condition for a logged-out user) — then log back in AS the author and confirm you CAN still view it.

**End-of-session commit & push to GitHub:**

> 💻 **TYPE THIS** (in VS Code's integrated terminal — or use the Source Control panel, both explained in Session 1)
> ```
> git add .
> git commit -m "Add custom 403 page, flash messages, password reset, and draft privacy fix"
> git push
> ```

---

---
*Full code for this session is in [`solution/`](./solution/).*