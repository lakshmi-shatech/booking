from django.urls import path
from . import views

urlpatterns = [
    path("", views.home, name="home"),
    path("book/<int:movie_id>/", views.book_ticket, name="book"),
]