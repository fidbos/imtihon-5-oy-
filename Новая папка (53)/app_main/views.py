from django.shortcuts import render

from .models import Post


def home_page(request):
    postlar = Post.objects.all()

    return render(
        request=request,
        template_name="home_page.html",
        context={ "postlar": postlar }
    )
