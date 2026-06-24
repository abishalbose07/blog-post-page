from django.shortcuts import render, redirect
from .models import Post
from django.http import Http404, HttpResponse
from django.core.paginator import Paginator
from .forms import ContactForm
import logging


def index(request):
    blog_title = "My Blog"
    posts = Post.objects.all()

    return render(
        request,
        "index.html",
        {
            "blog_title": blog_title,
            "posts": posts
        }
    )


def detail(request, post_id):
    try:
        post = Post.objects.get(pk=post_id)
    except Post.DoesNotExist:
        raise Http404("Post does not exist")

    return render(request, "detail.html", {"post": post})


def old(request):
    return redirect("new")


def new(request):
    return HttpResponse("This is the redirected page.")


def contact(request):

    form = ContactForm()
    success = False

    if request.method == "POST":

        form = ContactForm(request.POST)

        if form.is_valid():

            print(form.cleaned_data)

            success = True

            form = ContactForm()

    return render(
        request,
        "contact.html",
        {
            "form": form,
            "success": success
        }
    )


def about(request):
    return render(request, "about.html")