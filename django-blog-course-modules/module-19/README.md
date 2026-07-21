# Module 19 — October 19 (3 hours)

**Part of:** Screen Consolidation, Bug Fixes, UI Improvements, Presentations & Reviews

[⬅ Back to course overview](../README.md)

---

## Session 19 · October 19 (3 hours)

### Part A: Category filtering (60 minutes)

**Step 1 — Update the view to read a `category` query parameter**

> 📄 **CODE** — `blog/views.py` (update `PostListView`)
> ```python
> class PostListView(ListView):
>     model = Post
>     template_name = "blog/post_list.html"
>     context_object_name = "page_obj"
>     paginate_by = 6
>
>     def get_queryset(self):
>         qs = Post.objects.filter(status="published").order_by("-created_at")
>         category_slug = self.request.GET.get("category")
>         if category_slug:
>             qs = qs.filter(category__name__iexact=category_slug)
>         return qs
>
>     def get_context_data(self, **kwargs):
>         context = super().get_context_data(**kwargs)
>         context["categories"] = Category.objects.all()
>         return context
> ```

🔍 **WHAT THIS MEANS:** `self.request.GET.get("category")` — same query-string-reading technique from Session 8's pagination, now reused for a totally different purpose. `category__name__iexact=category_slug` — a DOUBLE field lookup: `category__name` reaches ACROSS the ForeignKey relationship (Session 7) to check the related Category's `name`, and `__iexact` means "exactly equal, ignoring uppercase/lowercase differences."

**Step 2 — Link category names to filtered views**

> 📄 **CODE** — update the categories sidebar in `blog/templates/blog/post_list.html` (from Session 9)
> ```html
> <ul class="list-unstyled">
>   <li><a href="{% url 'home' %}">All Categories</a></li>
>   {% for category in categories %}
>     <li><a href="?category={{ category.name }}">{{ category.name }}</a> ({{ category.posts.count }})</li>
>   {% endfor %}
> </ul>
> ```

Test: click a category link, confirm the URL changes to something like `?category=Tech` and the list correctly narrows down. Confirm pagination on a filtered category correctly stays filtered when clicking "Next" (thanks to Session 18's fix).

---

### Part B: Basic search (60 minutes)

**Step 1 — Update the view again to also handle a `q` parameter**

> 📄 **CODE** — `blog/views.py` (update `get_queryset` further)
> ```python
> def get_queryset(self):
>     qs = Post.objects.filter(status="published").order_by("-created_at")
>     category_slug = self.request.GET.get("category")
>     if category_slug:
>         qs = qs.filter(category__name__iexact=category_slug)
>     query = self.request.GET.get("q")
>     if query:
>         qs = qs.filter(title__icontains=query) | qs.filter(content__icontains=query)
>     return qs
> ```

🔍 **WHAT THIS MEANS:** `qs.filter(title__icontains=query) | qs.filter(content__icontains=query)` — the pipe `|` here combines two QuerySets with an OR: "match if the search term appears in the title, OR if it appears in the content" (recall Session 16's `Q` objects — this pipe syntax between two full querysets is a slightly different, simpler way to express a similar "OR" idea for this specific case).

**Step 2 — Add a search box**

> 📄 **CODE** — add near the top of `blog/templates/blog/post_list.html`, inside the content block
> ```html
> <form method="get" class="d-flex mb-4">
>   <input type="text" name="q" class="form-control me-2" placeholder="Search posts..." value="{{ request.GET.q }}">
>   <button class="btn btn-outline-primary">Search</button>
> </form>
> ```

🔍 **WHAT THIS MEANS:** `method="get"` — unlike our create/edit/login forms (all `method="post"`), search uses GET, because searching doesn't change any data — it just requests a filtered VIEW of existing data, which is exactly what GET is meant for (recall Session 1!). This also means search terms show up right in the URL (`?q=django`), making search results bookmarkable and shareable. `value="{{ request.GET.q }}"` keeps the typed search term visible in the box after submitting, instead of the box clearing itself.

Test: search for a word you know appears in one of your posts, confirm it filters correctly. Try combining a category click AND a search — you'll notice this reveals a small remaining rough edge (searching resets any active category selection, since our search form doesn't currently carry the category parameter forward) — note it as a stretch-goal bug for anyone who wants extra practice, but it's not required to fix for this course.

---

### Part C: Verifying query efficiency with Debug Toolbar (60 minutes)

🔍 **WHAT THIS MEANS: Revisiting Session 6 and Session 7's efficiency concepts**

Now that our homepage query has grown more complex (filtering, searching, categories, tags, author all showing on each card), it's a good moment to verify we're not accidentally causing the "N+1 problem" first mentioned in Session 7.

**Step 1 — Check the current query count**

With Debug Toolbar active (Session 6), load the homepage and click the "SQL" panel. Count how many separate queries ran. With 6 posts per page, each showing an author and possibly a category, you may see MORE than just 1-2 queries — likely one extra query per post to fetch its author, and another for its category.

**Step 2 — Optimize with select_related and prefetch_related**

> 📄 **CODE** — `blog/views.py` (final version of `get_queryset` for `PostListView`)
> ```python
> def get_queryset(self):
>     qs = Post.objects.filter(status="published").select_related("category", "author").prefetch_related("tags").order_by("-created_at")
>     category_slug = self.request.GET.get("category")
>     if category_slug:
>         qs = qs.filter(category__name__iexact=category_slug)
>     query = self.request.GET.get("q")
>     if query:
>         qs = qs.filter(title__icontains=query) | qs.filter(content__icontains=query)
>     return qs
> ```

🔍 **WHAT THIS MEANS:** Recall from Session 7: `select_related` is for ForeignKey relationships (`category`, `author` — both "one related object per post"), combining them into the SAME query using a SQL JOIN behind the scenes. `prefetch_related` is for many-to-many relationships (`tags`), using a SEPARATE but efficient second query instead of a JOIN (many-to-many relationships can't be efficiently combined into a single JOIN the same way).

Refresh the homepage with Debug Toolbar open again — you should now see the total query count drop significantly, even though the page displays exactly the same information as before. This is a real, measurable performance improvement, and you can literally watch the number go down.

**End-of-session commit & push to GitHub:**

> 💻 **TYPE THIS** (in VS Code's integrated terminal — or use the Source Control panel, both explained in Session 1)
> ```
> git add .
> git commit -m "Add category filtering, search, and query optimization"
> git push
> ```

---

---
*Full code for this session is in [`solution/`](./solution/).*