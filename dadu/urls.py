from django.urls import path

from .views import index, main

urlpatterns = [
    path("", index.index, name="index"),
    path("main/", main.main, name="main"),
]
