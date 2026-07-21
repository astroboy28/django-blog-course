# Module 17 — October 15 (6 hours)

**Part of:** Screen Consolidation, Bug Fixes, UI Improvements, Presentations & Reviews

[⬅ Back to course overview](../README.md)

---

## Session 17 · October 15 (6 hours)

*6-hour session — plan hourly breaks.*

### Part A: Design audit — looking at our whole app with fresh eyes (45 minutes)

As a class, click through EVERY page we've built, in order: homepage, a post detail page, create form, edit form, delete confirmation, my posts, register, login, logout, password reset (all four screens), about, contact. On a shared whiteboard or doc, list every inconsistency anyone spots — button colors that don't match, spacing that looks cramped, missing "no results" messages, anything that just feels unfinished. Keep this list — we'll work through it for the rest of today and next session.

---

### Part B: Understanding template includes (30 minutes)

🔍 **WHAT THIS MEANS: Repetition is a warning sign**

If you look closely, `post_list.html` and `my_posts.html` both contain nearly IDENTICAL card markup for displaying a post — we wrote that HTML twice. In programming, repeated code is a problem: if we want to change how a post card looks, we'd have to remember to update it in multiple places, and it's easy to forget one. Django's `{% include %}` tag solves this by letting us write a piece of template ONCE, in its own small file, and reuse it anywhere.

---

### Part C: Extracting the post card partial (90 minutes)

**Step 1 — Create a partials folder**

🔍 **WHAT THIS MEANS: The underscore naming convention**

Create a new folder: `blog/templates/blog/partials/`. Files meant to be `{% include %}`d (rather than used as a full page on their own) are conventionally named starting with an underscore, like `_post_card.html` — this is just a naming habit that signals "this file is a reusable piece, not a full page," it has no special technical meaning to Django itself.

**Step 2 — Move the card markup into its own file**

> 📄 **CODE** — `blog/templates/blog/partials/_post_card.html`
> ```html
> <div class="col-md-4 mb-4">
>   <div class="card h-100 shadow-sm">
>     {% if post.cover_image %}
>       <img src="{{ post.cover_image.url }}" class="card-img-top" alt="{{ post.title }}">
>     {% else %}
>       <div class="bg-secondary text-white text-center py-5">No Image</div>
>     {% endif %}
>     <div class="card-body">
>       <h5 class="card-title">{{ post.title }}</h5>
>       <p class="text-muted small">By {{ post.author.username }} · {{ post.created_at|date:"M d, Y" }}</p>
>       <p class="card-text">{{ post.content|truncatewords:20 }}</p>
>       <a href="{% url 'post_detail' post.slug %}" class="btn btn-primary btn-sm">Read more</a>
>       {% if post.author == request.user %}
>         <a href="{% url 'post_edit' post.slug %}" class="btn btn-outline-secondary btn-sm">Edit</a>
>         <a href="{% url 'post_delete' post.slug %}" class="btn btn-outline-danger btn-sm">Delete</a>
>       {% endif %}
>     </div>
>   </div>
> </div>
> ```

🔍 **WHAT THIS MEANS, what's new here compared to our earlier card code:**
- `{% else %}<div class="bg-secondary text-white text-center py-5">No Image</div>{% endif %}` — this is a fix from our audit list: posts with no cover image previously just showed nothing where the image would be, looking broken. Now they show a clean gray placeholder box instead.
- The Edit/Delete buttons check `{% if post.author == request.user %}` right here now, which means this ONE partial safely works both on `post_list.html` (mixed authors, so the check matters) AND `my_posts.html` (all posts belong to the viewer anyway, so the check always passes there) — one file, two contexts, no duplicated logic.

**Step 3 — Use `{% include %}` in both templates**

> 📄 **CODE** — `blog/templates/blog/post_list.html` (replace the entire `{% for post in page_obj %}...{% endfor %}` block)
> ```html
> <div class="row">
>   {% for post in page_obj %}
>     {% include "blog/partials/_post_card.html" %}
>   {% empty %}
>     <div class="col-12">
>       <p class="text-center text-muted py-5">No posts yet — <a href="{% url 'post_create' %}">write the first one!</a></p>
>     </div>
>   {% endfor %}
> </div>
> ```

> 📄 **CODE** — `blog/templates/blog/my_posts.html` (same replacement)
> ```html
> <div class="row">
>   {% for post in page_obj %}
>     {% include "blog/partials/_post_card.html" %}
>   {% empty %}
>     <div class="col-12">
>       <p class="text-center text-muted py-5">You haven't written any posts yet — <a href="{% url 'post_create' %}">start now!</a></p>
>     </div>
>   {% endfor %}
> </div>
> ```

🔍 **WHAT THIS MEANS:** `{% include "blog/partials/_post_card.html" %}` — for every loop iteration, Django inserts the ENTIRE contents of that partial file right here, automatically making the current `post` variable available inside it (since `{% include %}` shares the surrounding template's context by default — you didn't have to do anything special to pass `post` in). This also fixes another audit item: our friendlier "no posts yet" empty-state messages, now with a helpful call-to-action link instead of a plain sentence.

**Step 4 — Extract pagination too, the same way**

> 📄 **CODE** — `blog/templates/blog/partials/_pagination.html`
> ```html
> {% if page_obj.has_other_pages %}
> <nav>
>   <ul class="pagination justify-content-center">
>     {% if page_obj.has_previous %}
>       <li class="page-item"><a class="page-link" href="?page={{ page_obj.previous_page_number }}">Previous</a></li>
>     {% endif %}
>     <li class="page-item disabled"><span class="page-link">Page {{ page_obj.number }} of {{ page_obj.paginator.num_pages }}</span></li>
>     {% if page_obj.has_next %}
>       <li class="page-item"><a class="page-link" href="?page={{ page_obj.next_page_number }}">Next</a></li>
>     {% endif %}
>   </ul>
> </nav>
> {% endif %}
> ```

🔍 **WHAT THIS MEANS:** We added `{% if page_obj.has_other_pages %}` around the whole thing — another audit fix — so the pagination bar doesn't awkwardly show up on pages with only 1 page's worth of posts. Now replace the old inline pagination HTML in BOTH `post_list.html` and `my_posts.html` with simply:

> 📄 **CODE**
> ```html
> {% include "blog/partials/_pagination.html" %}
> ```

---

### Part D: Break, then navbar consolidation with active-link highlighting (60 minutes)

**Step 1 — Highlight the current page in the navbar**

🔍 **WHAT THIS MEANS: `request.resolver_match`**

Django automatically attaches information about WHICH url pattern matched the current request onto `request.resolver_match`. We can use its `.url_name` to compare against each nav link and add a highlighted "active" style to whichever one matches.

> 📄 **CODE** — update the navbar links in `blog/templates/blog/base.html`
> ```html
> <a class="nav-link text-white {% if request.resolver_match.url_name == 'home' %}fw-bold text-decoration-underline{% endif %}" href="{% url 'home' %}">Home</a>
> ```

Apply the same pattern to your other navbar links (About, Contact, My Posts), each checking against its own `url_name`.

**Step 2 — Responsive navbar (mobile-friendly)**

Since we're auditing the WHOLE UI, let's also make sure our navbar doesn't break on small screens. Update the `<nav>` markup to use Bootstrap's proper collapsible navbar structure:

> 📄 **CODE** — `blog/templates/blog/base.html`, full navbar replacement
> ```html
> <nav class="navbar navbar-expand-lg navbar-dark bg-dark px-3">
>   <a class="navbar-brand" href="{% url 'home' %}">DjangoBlog</a>
>   <button class="navbar-toggler" type="button" data-bs-toggle="collapse" data-bs-target="#navMenu">
>     <span class="navbar-toggler-icon"></span>
>   </button>
>   <div class="collapse navbar-collapse" id="navMenu">
>     <div class="navbar-nav me-auto">
>       <a class="nav-link" href="{% url 'home' %}">Home</a>
>       <a class="nav-link" href="{% url 'about' %}">About</a>
>       <a class="nav-link" href="{% url 'contact' %}">Contact</a>
>     </div>
>     <div class="navbar-nav">
>       <a class="btn btn-outline-light btn-sm me-2 my-1" href="{% url 'post_create' %}">New Post</a>
>       {% if request.user.is_authenticated %}
>         <a class="nav-link" href="{% url 'my_posts' %}">My Posts</a>
>         <span class="navbar-text text-white me-2">Hi, {{ request.user.username }}</span>
>         <a class="btn btn-outline-light btn-sm my-1" href="{% url 'logout' %}">Logout</a>
>       {% else %}
>         <a class="btn btn-outline-light btn-sm me-2 my-1" href="{% url 'login' %}">Login</a>
>         <a class="btn btn-outline-light btn-sm my-1" href="{% url 'register' %}">Register</a>
>       {% endif %}
>     </div>
>   </div>
> </nav>
> ```

We also need Bootstrap's JavaScript bundle for the collapsible menu button to actually work — add this just before the closing `</body>` tag:

> 📄 **CODE** — `blog/templates/blog/base.html`
> ```html
> <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.3/dist/js/bootstrap.bundle.min.js"></script>
> </body>
> ```

Test by shrinking your browser window (or using DevTools' device toolbar) — the navbar links should collapse into a hamburger menu icon on narrow screens.

---

### Part E: Responsive image and card polish, then wrap-up bug triage (105 minutes)

**Step 1 — Fix images that look stretched or oddly cropped**

> 📄 **CODE** — `blog/static/blog/css/style.css` (add these rules)
> ```css
> .card-img-top {
>   height: 200px;
>   object-fit: cover;
> }
> ```

🔍 **WHAT THIS MEANS:** `object-fit: cover` tells the browser "fill this fixed height box completely, cropping the image if necessary, but NEVER stretch or squish it out of proportion." Without this, differently-shaped uploaded images would make our cards look inconsistent and messy.

**Step 2 — Full responsive walkthrough**

At mobile width, click through every page again. Fix anything that overflows or looks cramped — common culprits: buttons wrapping awkwardly (add `mb-1` or `me-1` spacing classes where needed), long titles overflowing card boundaries (Bootstrap's cards usually handle this fine, but double check).

**Step 3 — Collect the shared bug backlog**

As a class, create a shared list (a simple shared Google Doc, or GitHub Issues if your students have repos set up) combining: (a) everything from today's Part A audit not yet fixed, (b) any new bugs found during today's testing, (c) anything students personally noticed while building over the past weeks. Divide this list into rough categories: "data bugs," "UI bugs," "feature requests" — we'll tackle "data bugs" first, in Session 18.

**End-of-session commit & push to GitHub:**

> 💻 **TYPE THIS** (in VS Code's integrated terminal — or use the Source Control panel, both explained in Session 1)
> ```
> git add .
> git commit -m "Consolidate templates with partials, responsive navbar, image styling fixes"
> git push
> ```

---

---
*Full code for this session is in [`solution/`](./solution/).*