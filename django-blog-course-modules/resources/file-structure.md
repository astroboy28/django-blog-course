[⬅ Back to course overview](../README.md)

---

# Appendix B — Final Project File Structure

```
djangoblog/
├── config/
│   ├── settings.py
│   ├── urls.py
│   └── wsgi.py
├── blog/
│   ├── migrations/
│   ├── static/blog/css/style.css
│   ├── templates/blog/
│   │   ├── base.html
│   │   ├── post_list.html
│   │   ├── post_detail.html
│   │   ├── post_form.html
│   │   ├── post_confirm_delete.html
│   │   ├── my_posts.html
│   │   ├── register.html / login.html
│   │   ├── password_reset.html / password_reset_done.html
│   │   ├── password_reset_confirm.html / password_reset_complete.html
│   │   ├── 403.html / 404.html / 500.html
│   │   ├── about.html / contact.html
│   │   └── partials/_post_card.html, _pagination.html
│   ├── models.py       # Category, Tag, Post
│   ├── forms.py         # PostForm, RegisterForm
│   ├── views.py         # CBVs: List/Detail/Create/Update/Delete, MyPosts, Register, custom_403
│   ├── urls.py
│   ├── admin.py
│   ├── apps.py           # loads signals.py
│   └── signals.py       # image cleanup on delete
├── media/post_covers/    # uploaded images (gitignored)
├── .env                  # gitignored — secrets live here
├── .gitignore
├── requirements.txt
└── manage.py
```

---
