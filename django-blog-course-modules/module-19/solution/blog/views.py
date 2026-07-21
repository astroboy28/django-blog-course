# --- Step 1 — Update the view to read a `category` query parameter ---
class PostListView(ListView):
    model = Post
    template_name = "blog/post_list.html"
    context_object_name = "page_obj"
    paginate_by = 6

    def get_queryset(self):
        qs = Post.objects.filter(status="published").order_by("-created_at")
        category_slug = self.request.GET.get("category")
        if category_slug:
            qs = qs.filter(category__name__iexact=category_slug)
        return qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context["categories"] = Category.objects.all()
        return context

# --- Step 1 — Update the view again to also handle a `q` parameter ---
def get_queryset(self):
    qs = Post.objects.filter(status="published").order_by("-created_at")
    category_slug = self.request.GET.get("category")
    if category_slug:
        qs = qs.filter(category__name__iexact=category_slug)
    query = self.request.GET.get("q")
    if query:
        qs = qs.filter(title__icontains=query) | qs.filter(content__icontains=query)
    return qs

# --- Step 2 — Optimize with select_related and prefetch_related ---
def get_queryset(self):
    qs = Post.objects.filter(status="published").select_related("category", "author").prefetch_related("tags").order_by("-created_at")
    category_slug = self.request.GET.get("category")
    if category_slug:
        qs = qs.filter(category__name__iexact=category_slug)
    query = self.request.GET.get("q")
    if query:
        qs = qs.filter(title__icontains=query) | qs.filter(content__icontains=query)
    return qs
