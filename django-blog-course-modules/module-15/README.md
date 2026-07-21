# Module 15 — October 8 (6 hours)

**Part of:** User Registration, Login/Logout, Per-User Data Management

[⬅ Back to course overview](../README.md)

---

## Session 15 · October 8 (6 hours)

*6-hour session — this is the most important security lesson in the whole course. Take breaks roughly every hour.*

### Part A: Connecting posts to their authors (60 minutes)

🔍 **WHAT THIS MEANS: Why this is a ForeignKey, just like Category**

Remember Session 7? "One category can have many posts, but each post has only one category" — a ForeignKey relationship. The exact same logic applies here: one USER can write many posts, but each post has exactly one author. We use the identical `ForeignKey` tool, just pointing at Django's built-in `User` model instead of our own `Category` model.

**Step 1 — Add the author field**

> 📄 **CODE** — `blog/models.py` (add the import and the new field)
> ```python
> from django.conf import settings
>
> class Post(models.Model):
>     # ...existing fields...
>     author = models.ForeignKey(
>         settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name="posts"
>     )
>     # ...rest of the class...
> ```

🔍 **WHAT THIS MEANS:**
- `settings.AUTH_USER_MODEL` — rather than importing and writing `User` directly, Django's official best practice is to reference it through this settings value. This is a habit worth building now, even though for our project it points to the same built-in `User` model either way.
- `on_delete=models.CASCADE` — unlike Category's `SET_NULL` (Session 7), here we choose `CASCADE`, meaning "if a user account is ever deleted, delete all of THEIR posts too." This is a reasonable choice for authorship — a post without any author at all doesn't really make sense for our blog.
- `related_name="posts"` — wait, didn't we already use `related_name="posts"` for Category?! **This will actually cause an error** — Django requires related names to be unique per model being pointed to. Let's use `related_name="posts"` here since `User` doesn't already have anything called `.posts`, and it's fine that it's the SAME string as Category's related_name, since they point to DIFFERENT models (`Category.posts` and `user.posts` don't conflict with each other).

**Step 2 — Migrate, and handle the "existing rows" prompt**

> 💻 **TYPE THIS**
> ```
> python manage.py makemigrations
> ```

Since we already have real posts in our database from earlier sessions, and `author` is a REQUIRED field (no `blank=True`/`null=True` this time — every post SHOULD have an author), Django will interrupt with the "provide a default" prompt we first saw back in Session 5:

> ⚠️ **COMMON MISTAKES — walking through the actual prompt**
> ```
> You are trying to add a non-nullable field 'author' to post without a default...
> 1) Provide a one-off default now (will be set on all existing rows)
> 2) Quit and manually define a default in models.py
> ```
> Type `1`, press Enter. It will then ask for the actual default VALUE — type `1` again (this assumes your very first-ever superuser account has database ID `1`, which is almost always true if it was the first account you created — you can double check by looking up your username in `/admin/` under "Users" and confirming its ID). This assigns all our existing test posts to that account as a one-time fix, purely so old data doesn't break.

> 💻 **TYPE THIS**
> ```
> python manage.py migrate
> ```

---

### Part B: Break (15 min), then protecting Create with LoginRequiredMixin (60 minutes)

🔍 **WHAT THIS MEANS: Mixins**

A **mixin** is a small class designed to be combined with another class to add ONE specific piece of extra behavior, without having to rewrite that behavior from scratch every time. `LoginRequiredMixin` adds exactly one behavior: "before doing anything else, check if the user is logged in — if not, redirect them to the login page."

**Step 1 — Protect PostCreateView**

> 📄 **CODE** — `blog/views.py`
> ```python
> from django.contrib.auth.mixins import LoginRequiredMixin
>
> class PostCreateView(LoginRequiredMixin, CreateView):
>     model = Post
>     form_class = PostForm
>     template_name = "blog/post_form.html"
>     login_url = "login"
>
>     def form_valid(self, form):
>         form.instance.author = self.request.user
>         return super().form_valid(form)
>
>     def get_success_url(self):
>         return reverse_lazy("post_detail", kwargs={"slug": self.object.slug})
> ```

🔍 **WHAT THIS MEANS, line by line**

- `class PostCreateView(LoginRequiredMixin, CreateView):` — **order matters here**: mixins always go BEFORE the main view class in the parentheses. This is a firm Django convention, not just a style choice — Python processes these left to right, and `LoginRequiredMixin` needs to run its login check before `CreateView`'s own logic kicks in.
- `login_url = "login"` — tells the mixin WHICH url name to redirect an unauthenticated visitor to (matching the `name="login"` we set in Session 14's `config/urls.py`).
- `def form_valid(self, form):` — we override this again (same method we saw for `RegisterView` in Session 14), but this time for a different purpose.
- `form.instance.author = self.request.user` — 🔍 **WHAT THIS MEANS:** `form.instance` is the NOT-YET-SAVED `Post` object the form is about to create. We manually set its `author` field to whoever is currently logged in (`self.request.user`), BEFORE calling `super().form_valid(form)`, which is what actually triggers the real database save. This is exactly WHY we don't include `author` in `PostForm`'s `fields` list (Session 11) — we never want a user typing/choosing an arbitrary author; it should always automatically be themselves.

**Step 2 — Test it**

Log out completely, then try visiting `/posts/new/` directly by typing the URL. You should be automatically redirected to `/login/?next=/posts/new/`. 🔍 **WHAT THIS MEANS:** the `?next=/posts/new/` part is a query string (remember Session 8!) that Django's login view automatically reads — after you successfully log in, it sends you right back to the page you originally wanted, instead of just dumping you on the homepage.

Now log back in and create a new post — check the admin panel afterward, and confirm the `author` column correctly shows your logged-in account.

---

### Part C: Ownership checks with UserPassesTestMixin (90 minutes)

🔍 **WHAT THIS MEANS: The difference between "logged in" and "the right person"**

`LoginRequiredMixin` only checks "is SOMEONE logged in" — it does NOT check WHICH post they're trying to edit belongs to THEM specifically. Right now, any logged-in user could still edit or delete ANY other user's post. We need one more layer.

**Step 1 — Protect Update and Delete**

> 📄 **CODE** — `blog/views.py`
> ```python
> from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
>
> class PostUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
>     model = Post
>     form_class = PostForm
>     template_name = "blog/post_form.html"
>     login_url = "login"
>
>     def test_func(self):
>         return self.get_object().author == self.request.user
>
>     def get_success_url(self):
>         return reverse_lazy("post_detail", kwargs={"slug": self.object.slug})
>
> class PostDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
>     model = Post
>     template_name = "blog/post_confirm_delete.html"
>     login_url = "login"
>     success_url = reverse_lazy("home")
>
>     def test_func(self):
>         return self.get_object().author == self.request.user
> ```

🔍 **WHAT THIS MEANS, line by line**

- `class PostUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):` — now stacking TWO mixins. Django checks them left to right: first "are you logged in at all," then "do you pass this specific test."
- `def test_func(self):` — `UserPassesTestMixin` requires us to define this exact method ourselves — it doesn't know WHAT test to run unless we tell it. It should return `True` (allowed) or `False` (blocked).
- `self.get_object()` — a method that comes from `UpdateView`/`DeleteView` themselves (same mechanism `DetailView` used back in Session 9 to find the right post using the URL's slug) — it fetches the specific `Post` object being requested.
- `.author == self.request.user` — compares the post's actual author to whoever is currently logged in. If they match, `True` (allowed); if not, `False` (blocked — Django automatically returns a 403 Forbidden response, a status code we haven't seen yet: it specifically means "I understand your request, and I'm refusing it on purpose," different from a 404 "I couldn't find it at all").

**Step 2 — Test it as two different users**

This is important enough to do carefully, as a class, in pairs:
1. Student A logs in, creates a post, and copies its edit URL (e.g., `/posts/my-post/edit/`).
2. Student A logs out; Student B logs in (or registers a new second account).
3. Student B pastes Student A's edit URL directly into the browser.
4. ✅ **CHECKPOINT:** Student B should see a 403 Forbidden error page (Django's plain default one, for now — we build a nicer custom one in Session 16), NOT the edit form.

---

### Part D: Break (15 min), then the "My Posts" dashboard (75 minutes)

🔍 **WHAT THIS MEANS: Per-user data views**

So far, our homepage shows EVERYONE's published posts mixed together. Logged-in users also need a private page showing ONLY the posts THEY personally wrote (including their own drafts) — a personal dashboard.

**Step 1 — Write the view**

> 📄 **CODE** — `blog/views.py`
> ```python
> class MyPostsView(LoginRequiredMixin, ListView):
>     model = Post
>     template_name = "blog/my_posts.html"
>     context_object_name = "page_obj"
>     paginate_by = 6
>     login_url = "login"
>
>     def get_queryset(self):
>         return Post.objects.filter(author=self.request.user).order_by("-created_at")
> ```

🔍 **WHAT THIS MEANS:** This looks almost identical to `PostListView` from Session 9, but with two key differences: `LoginRequiredMixin` is added (you must be logged in to have "my posts" at all), and `get_queryset` filters by `author=self.request.user` instead of `status="published"` — meaning this page intentionally shows the CURRENT user's drafts too, since they should be able to see and manage their own unpublished work.

**Step 2 — Add the URL**

> 📄 **CODE** — `blog/urls.py`
> ```python
> from .views import (
>     PostListView, PostDetailView, PostCreateView, PostUpdateView,
>     PostDeleteView, RegisterView, MyPostsView, about, contact
> )
>
> urlpatterns = [
>     path("", PostListView.as_view(), name="home"),
>     path("my-posts/", MyPostsView.as_view(), name="my_posts"),
>     path("register/", RegisterView.as_view(), name="register"),
>     path("posts/new/", PostCreateView.as_view(), name="post_create"),
>     path("posts/<slug:slug>/edit/", PostUpdateView.as_view(), name="post_edit"),
>     path("posts/<slug:slug>/delete/", PostDeleteView.as_view(), name="post_delete"),
>     path("posts/<slug:slug>/", PostDetailView.as_view(), name="post_detail"),
>     path("about/", about, name="about"),
>     path("contact/", contact, name="contact"),
> ]
> ```

**Step 3 — Build the template, showing owner-only Edit/Delete buttons**

> 📄 **CODE** — `blog/templates/blog/my_posts.html`
> ```html
> {% extends "blog/base.html" %}
> {% block title %}My Posts{% endblock %}
> {% block content %}
> <h1>My Posts</h1>
> <div class="row">
>   {% for post in page_obj %}
>     <div class="col-md-4 mb-4">
>       <div class="card h-100">
>         {% if post.cover_image %}
>           <img src="{{ post.cover_image.url }}" class="card-img-top" alt="{{ post.title }}">
>         {% endif %}
>         <div class="card-body">
>           <h5 class="card-title">{{ post.title }} <span class="badge bg-secondary">{{ post.status }}</span></h5>
>           <p class="card-text">{{ post.content|truncatewords:20 }}</p>
>           <a href="{% url 'post_detail' post.slug %}" class="btn btn-primary btn-sm">View</a>
>           <a href="{% url 'post_edit' post.slug %}" class="btn btn-outline-secondary btn-sm">Edit</a>
>           <a href="{% url 'post_delete' post.slug %}" class="btn btn-outline-danger btn-sm">Delete</a>
>         </div>
>       </div>
>     </div>
>   {% empty %}
>     <p>You haven't written any posts yet.</p>
>   {% endfor %}
> </div>
> {% endblock %}
> ```

🔍 **WHAT THIS MEANS:** Notice this template does NOT need any `{% if post.author == request.user %}` check around the Edit/Delete buttons — because `get_queryset` already guarantees EVERY post shown on this page belongs to the current user. We only need that kind of ownership check in templates that show a MIX of everyone's posts (which we'll add to `post_detail.html` next).

**Step 4 — Add owner-only buttons to the shared detail page, and a "My Posts" navbar link**

> 📄 **CODE** — update `blog/templates/blog/post_detail.html` (replace the existing Edit/Delete lines from Session 10)
> ```html
> {% if post.author == request.user %}
>   <a href="{% url 'post_edit' post.slug %}" class="btn btn-sm btn-outline-secondary">Edit</a>
>   <a href="{% url 'post_delete' post.slug %}" class="btn btn-sm btn-outline-danger">Delete</a>
> {% endif %}
> <p class="text-muted">By {{ post.author.username }} on {{ post.created_at|date:"M d, Y" }}</p>
> ```

> 📄 **CODE** — add to the navbar in `blog/templates/blog/base.html`, inside the `{% if request.user.is_authenticated %}` block from Session 14
> ```html
> <a class="btn btn-outline-light btn-sm" href="{% url 'my_posts' %}">My Posts</a>
> ```

---

### Part E: Full-app regression testing, two users, everything together (90 minutes)

Working in the same A/B pairs from Part C, walk through this ENTIRE checklist together:

- [ ] Both students register brand-new accounts (or reuse existing test ones).
- [ ] Student A creates a post WITH an image, sets it to "published."
- [ ] Student A creates a second post, sets it to "draft."
- [ ] Confirm Student A's "My Posts" page shows BOTH posts (draft included).
- [ ] Confirm the public homepage shows ONLY the published one (not yet filtered for drafts on the homepage specifically — we finish that rule properly in Session 16, so it's okay if this isn't perfect yet; note it as a known gap).
- [ ] Student B logs in, visits Student A's published post, confirms NO Edit/Delete buttons appear.
- [ ] Student B tries pasting Student A's edit URL directly — confirms 403.
- [ ] Student B creates their OWN post — confirms it appears correctly on their "My Posts" and correctly shows Edit/Delete buttons for themselves.
- [ ] Both log out — confirm the homepage is still fully viewable (reading posts should NEVER require login), but "New Post" (`/posts/new/`) redirects to login.

**End-of-session commit & push to GitHub:**

> 💻 **TYPE THIS** (in VS Code's integrated terminal — or use the Source Control panel, both explained in Session 1)
> ```
> git add .
> git commit -m "Add author field, ownership enforcement, and My Posts dashboard"
> git push
> ```

---

---
*Full code for this session is in [`solution/`](./solution/).*