from django.urls import path
from . import views
urlpatterns = [path("", views.home, name="home"), path("save/", views.save_drawing, name="save"), path("load/<int:drawing_id>/", views.load_drawing, name="load")]
