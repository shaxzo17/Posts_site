from django.shortcuts import render
from django.views import View
from django.shortcuts import render, redirect
from django.contrib import messages
from .models import Post
# Create your views here.



class IndexView(View):
    def get(self, request):
        return render(request, 'index.html')


from django.views.decorators.csrf import csrf_exempt

@csrf_exempt
def create_post(request):
    if request.method == "POST":
        content = request.POST.get("content", "").strip()
        if content:
            Post.objects.create(content=content, author=request.user)
            messages.success(request, "Post muvaffaqiyatli yaratildi!")
        else:
            messages.error(request, "Post bo‘sh bo‘lishi mumkin emas!")
        return redirect("index")
    else:
        return redirect("index")
