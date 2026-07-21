# --- Step 2 — Update the URL ---
from django.urls import path
from . import views

urlpatterns = [
    path("", views.post_list, name="home"),
    path("about/", views.about, name="about"),
    path("contact/", views.contact, name="contact"),
]

# --- Step 2 — Add the URL, with a slug placeholder ---
urlpatterns = [
    path("", views.post_list, name="home"),
    path("posts/<slug:slug>/", views.post_detail, name="post_detail"),
    path("about/", views.about, name="about"),
    path("contact/", views.contact, name="contact"),
]
