# Module 11 — September 18 (3 hours)

**Part of:** Forms, ModelForms, Validation, Error Display

[⬅ Back to course overview](../README.md)

---

## Session 11 · September 18 (3 hours)

### Part A: Why we need an explicit form class (20 minutes)

🔍 **WHAT THIS MEANS: The limits of `fields = [...]`**

Last session's `fields = ["title", "content", ...]` shortcut is convenient, but it hands ALL control to Django's defaults — we can't customize how each input LOOKS, add our OWN custom validation rules, or control error messages. Today we take back that control by writing an explicit **ModelForm**.

🔍 **WHAT THIS MEANS: ModelForm**

A `ModelForm` is a special kind of Django form class that's directly tied to a Model — it automatically knows what fields exist and what type of input each one needs (a `CharField` model field becomes a text `<input>`, a `TextField` becomes a `<textarea>`, etc.), while still letting us customize everything.

---

### Part B: Building PostForm (70 minutes)

**Step 1 — Create the forms file**

Create a new file: `blog/forms.py`

> 📄 **CODE** — `blog/forms.py`
> ```python
> from django import forms
> from .models import Post
>
> class PostForm(forms.ModelForm):
>     class Meta:
>         model = Post
>         fields = ["title", "content", "category", "tags", "status"]
>         widgets = {
>             "content": forms.Textarea(attrs={"rows": 8, "class": "form-control"}),
>             "title": forms.TextInput(attrs={"class": "form-control"}),
>             "category": forms.Select(attrs={"class": "form-select"}),
>             "status": forms.Select(attrs={"class": "form-select"}),
>         }
>
>     def clean_title(self):
>         title = self.cleaned_data["title"]
>         if len(title) < 5:
>             raise forms.ValidationError("Title must be at least 5 characters long.")
>         return title
> ```

🔍 **WHAT THIS MEANS, section by section**

- `class PostForm(forms.ModelForm):` — a new form class, inheriting from Django's `ModelForm`.
- `class Meta:` — a small "settings" class nested INSIDE the form. This exact pattern (`class Meta` nested inside a `ModelForm`) is standard Django structure — you'll see it constantly. It's just a place to configure the form without cluttering the main class body.
- `model = Post` — links this form to our `Post` model.
- `fields = [...]` — same idea as Session 10's `fields` list, just now living inside our own explicit form class instead of being written directly on the CBV.
- `widgets = {...}` — a dictionary letting us customize the actual HTML input element used for each field, AND add CSS classes (like `"form-control"`, a Bootstrap class that makes inputs look properly styled) so our form looks polished instead of using browser-default styling.
- `def clean_title(self):` — 🔍 **WHAT THIS MEANS: Field-level validation.** Django automatically looks for a method NAMED exactly `clean_<fieldname>` and, if it exists, runs it automatically during validation, specifically for that one field.
- `title = self.cleaned_data["title"]` — `self.cleaned_data` is a dictionary Django builds containing every field's value AFTER Django's own basic checks have already passed (e.g., "is this actually text," "is this within max_length"). We grab the `title` value out of it to inspect further ourselves.
- `if len(title) < 5:` — our OWN custom rule: titles must be at least 5 characters.
- `raise forms.ValidationError("...")` — if our rule fails, we "raise" (trigger) a validation error with a specific message. This STOPS the form from being considered valid, and the message will be shown to the user (we wire up the display in Part D).
- `return title` — **VERY IMPORTANT:** every `clean_<fieldname>` method MUST return the cleaned value at the end (even if you didn't change it), or Django will silently treat the field as empty. This is a very common beginner mistake — always remember the `return` line.

**Step 2 — Use `PostForm` inside our CBVs**

Update `blog/views.py` — replace the `fields = [...]` lines with `form_class = PostForm`:

> 📄 **CODE** — `blog/views.py` (only the relevant classes shown)
> ```python
> from .forms import PostForm
>
> class PostCreateView(CreateView):
>     model = Post
>     form_class = PostForm
>     template_name = "blog/post_form.html"
>
>     def get_success_url(self):
>         return reverse_lazy("post_detail", kwargs={"slug": self.object.slug})
>
> class PostUpdateView(UpdateView):
>     model = Post
>     form_class = PostForm
>     template_name = "blog/post_form.html"
>
>     def get_success_url(self):
>         return reverse_lazy("post_detail", kwargs={"slug": self.object.slug})
> ```

🔍 **WHAT THIS MEANS:** `form_class = PostForm` tells the CBV "don't build your own automatic form — use THIS specific form class I already wrote instead." Everything else about `CreateView`/`UpdateView` stays exactly the same as Session 10.

Refresh `/posts/new/` — visually, it should look almost identical, but now every input has the Bootstrap `form-control`/`form-select` styling from our widgets, and typing a title under 5 characters and submitting should show an error (we'll make that error look nicer in Part D — right now it'll show but not very prettily, using Django's default `.as_p` rendering).

---

### Part C: Validation deep dive — field-level vs. form-level (60 minutes)

🔍 **WHAT THIS MEANS: Field-level vs. form-level validation**

- **Field-level** (`clean_<fieldname>`) — checks ONE field in isolation, like we just did with `title`.
- **Form-level** (`clean`, no field name) — checks relationships BETWEEN multiple fields together, since sometimes a single field looks fine on its own but is only invalid in combination with another.

**Step 1 — Add a form-level validation rule**

> 📄 **CODE** — `blog/forms.py` (add this method to `PostForm`)
> ```python
> def clean(self):
>     cleaned_data = super().clean()
>     title = cleaned_data.get("title")
>     content = cleaned_data.get("content")
>     if title and content and title.lower() in content.lower()[:50]:
>         raise forms.ValidationError("Don't repeat the title verbatim at the start of the content.")
>     return cleaned_data
> ```

🔍 **WHAT THIS MEANS, line by line**

- `def clean(self):` — Django automatically calls this ONE special method (no field name suffix) after ALL individual field-level checks have already run.
- `cleaned_data = super().clean()` — get the dictionary of everything validated so far (calling the PARENT class's version first, same overriding pattern we've seen since Session 5's `save()`).
- `cleaned_data.get("title")` — we use `.get()` here instead of `["title"]` (like we did in `clean_title`) because it's SAFER at this point: if `title` already failed its OWN validation earlier, it might not exist in `cleaned_data` at all, and `.get()` returns `None` instead of crashing, whereas `["title"]` would raise a `KeyError`.
- `if title and content and title.lower() in content.lower()[:50]:` — only run this check if BOTH values exist (avoiding errors on missing data), then check if the lowercase title appears within the first 50 characters of the lowercase content.
- `raise forms.ValidationError(...)` — this time, since we didn't call it on a specific field, this becomes a "non-field error," shown separately (we'll display it distinctly in Part D).
- `return cleaned_data` — again, always required at the end of a `clean()` method.

**Step 2 — Test both validation rules together**

Try submitting the create-post form with: (a) a 3-character title (should trigger `clean_title`), (b) a title that's copy-pasted at the very start of the content (should trigger `clean`). Confirm both produce error messages (even in their currently-unstyled `.as_p` form).

---

### Part D: Manual form rendering with styled error display (30 minutes)

Right now `{{ form.as_p }}` gives us zero control over how errors LOOK. Let's take full manual control.

> 📄 **CODE** — `blog/templates/blog/post_form.html`
> ```html
> {% extends "blog/base.html" %}
> {% block title %}{% if object %}Edit Post{% else %}New Post{% endif %}{% endblock %}
> {% block content %}
> <h1>{% if object %}Edit Post{% else %}New Post{% endif %}</h1>
>
> {% if form.non_field_errors %}
>   <div class="alert alert-danger">{{ form.non_field_errors }}</div>
> {% endif %}
>
> <form method="post">
>   {% csrf_token %}
>   {% for field in form %}
>     <div class="mb-3">
>       {{ field.label_tag }}
>       {{ field }}
>       {% if field.errors %}
>         <div class="text-danger small">{{ field.errors|striptags }}</div>
>       {% endif %}
>     </div>
>   {% endfor %}
>   <button type="submit" class="btn btn-success">Save</button>
> </form>
> {% endblock %}
> ```

🔍 **WHAT THIS MEANS, line by line**

- `{% if form.non_field_errors %}` — checks if any errors came from our `clean()` method (form-level, not tied to one specific field) — this is exactly the kind of error our title/content overlap rule produces.
- `{% for field in form %}` — loops through EVERY field in the form, one at a time, letting us fully control the layout of each one, instead of Django auto-generating everything with `.as_p`.
- `{{ field.label_tag }}` — outputs a properly-linked `<label>` element for this specific field.
- `{{ field }}` — outputs just the actual input/textarea/select element itself (this is WHY our `widgets` dictionary from Part B matters — those CSS classes get applied right here).
- `{% if field.errors %}` — checks if THIS SPECIFIC field has any errors (this is exactly where our `clean_title` error would show up).
- `{{ field.errors|striptags }}` — Django's default error output includes an HTML `<ul><li>` wrapper; the `striptags` filter removes that extra markup, leaving just the plain error text, which we then style ourselves with our own `text-danger small` classes.

Refresh and test again — now your validation errors should show in red, right next to the specific field that failed, styled properly.

**End-of-session commit & push to GitHub:**

> 💻 **TYPE THIS** (in VS Code's integrated terminal — or use the Source Control panel, both explained in Session 1)
> ```
> git add .
> git commit -m "Add explicit PostForm with custom validation and styled error display"
> git push
> ```

---

---
*Full code for this session is in [`solution/`](./solution/).*