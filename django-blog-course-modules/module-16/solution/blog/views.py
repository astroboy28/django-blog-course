# --- Step 1 — Write a small view for it ---
def custom_403(request, exception=None):
    return render(request, "blog/403.html", status=403)

# --- Step 3 — Actually send a message from our view ---
from django.contrib import messages

class PostCreateView(LoginRequiredMixin, CreateView):
    model = Post
    form_class = PostForm
    template_name = "blog/post_form.html"
    login_url = "login"

    def form_valid(self, form):
        form.instance.author = self.request.user
        messages.success(self.request, "Post published successfully!")
        return super().form_valid(form)

    def get_success_url(self):
        return reverse_lazy("post_detail", kwargs={"slug": self.object.slug})

# --- Part D: Fixing draft visibility properly (45 minutes) ---
class PostDetailView(DetailView):
    model = Post
    template_name = "blog/post_detail.html"
    context_object_name = "post"

    def get_queryset(self):
        post = Post.objects.filter(status="published")
        if self.request.user.is_authenticated:
            post = Post.objects.filter(
                models.Q(status="published") | models.Q(author=self.request.user)
            )
        return post
