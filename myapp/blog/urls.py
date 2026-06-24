from django.urls import path
from . import views

urlpatterns=[
    path("",views.index,name="index"),
    path("post/<int:post_id>/",views.detail,name="detail"),
    path("old/",views.old,name="old"),
    path("new/",views.new,name="new"),
    path("contact/",views.contact,name="contact"),
    path("about/",views.about,name="about"),
]