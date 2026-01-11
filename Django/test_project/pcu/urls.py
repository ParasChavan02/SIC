from django.urls import path
from .import views

urlpattern=[
    path("abc",views.hello_word),
    path("xyz",views.hello)
]