from .models import Blog, Comment
from django.http import HttpResponse
from django.contrib.auth.models import User
from django.shortcuts import render, redirect
from django.contrib.auth import login
from django.views import View
from django.views.generic import TemplateView
from django.views.generic.detail import DetailView
from django.views.generic.edit import CreateView
from django.views.generic.list import MultipleObjectMixin
from django.contrib import messages
from django.contrib.auth.views import LogoutView
from django.views.generic.list import ListView


class blogtemplateview(MultipleObjectMixin, TemplateView):
    template_name = 'blog/blog.html'
    paginate_by = 2
    object_list = Blog.objects.all()

class blogcreateview(CreateView):
    model = Blog
    fields = '__all__'

class blogdetailview(DetailView):
    model = Blog

class commentview(View):    
    def post(self, request):
            if not request.user.is_authenticated:
                return HttpResponse("Login required", status=401)
            
            blog = request.POST.get('blog')
            comment_text = request.POST.get('comment')

            print(blog)
            print(comment_text)
            blog_obj = Blog.objects.get(id = blog)
            print(blog_obj)
            try :
                x = Comment(comment=comment_text, blog=blog_obj, user=request.user)
                x.save()
                return HttpResponse('commentted', status = 200)
            except:
                return HttpResponse('failed to comment', status = 400)
            

class usercommentview(ListView):
    model = Comment
    template_name = 'blog/comment_list.html'
    context_object_name = 'comments'

    def get_queryset(self):
        blog_id = self.kwargs['blog_id']
        return Comment.objects.filter(blog_id=blog_id).order_by('-created_at')

def register_view(request):
    if request.method == 'POST':
        username = request.POST.get('username', '').strip()
        email = request.POST.get('email', '').strip()
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')

        if not username or not email or not password1 or not password2:
            messages.error(request, "All fields are required.")
            return redirect('register')

        if password1 != password2:
            messages.error(request, "Passwords do not match.")
            return redirect('register')

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already taken.")
            return redirect('register')

        if User.objects.filter(email=email).exists():
            messages.error(request, "Email already registered.")
            return redirect('register')

        user = User.objects.create_user(username=username, email=email, password=password1)
        login(request, user)
        messages.success(request, "Registration successful. You are now logged in.")
        return redirect('blog') 

    return render(request, 'registration/register.html')


class CustomLogoutView(LogoutView):
    def get(self, request, *args, **kwargs):
        return self.post(request, *args, **kwargs)