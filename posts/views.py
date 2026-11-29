from django.shortcuts import render, redirect
from .models import Post, Like
from django.contrib.auth import authenticate, login, get_user_model, logout
from django.contrib import messages  
from django.contrib.auth.models import User
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.core.validators import validate_email
from django.contrib.auth.decorators import login_required
from django.views.decorators.http import require_POST
from django.shortcuts import get_object_or_404
from django.http import JsonResponse, HttpResponse


# Create your views here.
def landing(request):
    if request.user.is_authenticated:
        return redirect('index')

    latest = list(Post.objects.order_by('-created_at')[:4])
    context = {
        'featured': latest[0] if latest else None,
        'others': latest[1:],
        'post_count': Post.objects.count(),
    }
    return render(request, 'landing.html', context)

def index(request):
    posts= Post.objects.all()  
   
    return render(request, 'index.html', {'posts': posts})

def post(request, pk):
    posts = Post.objects.get(id=pk)

    liked = False

    if request.user.is_authenticated:
        liked = posts.likes.filter(user=request.user).exists()

    context = {
        'posts': posts,
        'liked': liked,
        'like_count': posts.likes.count(),
    }

    return render(request, 'post.html', context)

def login_view(request):
    if request.method == "POST":
        email = request.POST.get("email")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=email,
            password=password
        )

        if user is not None:
            login(request, user)
            return redirect("index")

        messages.error(request, "Invalid email or password.")

    return render(request, "login.html")

def signup_view(request):
    User = get_user_model()

    if request.method == "POST":
        first_name = request.POST.get("first_name", "").strip()
        last_name = request.POST.get("last_name", "").strip()
        username = request.POST.get("username", "").strip()
        email = request.POST.get("email", "").strip()
        password = request.POST.get("password", "")
        confirm_password = request.POST.get("confirm_password", "")

        if not all([first_name, last_name, username, email, password, confirm_password]):
            messages.error(request, "All fields are required.")

        else:
            if User.objects.filter(username__iexact=username).exists():
                messages.error(request, "That username is already taken.")

            elif User.objects.filter(email__iexact=email).exists():
                messages.error(request, "That email is already registered.")

            elif password != confirm_password:
                messages.error(request, "Passwords do not match.")

            else:
                try:
                    validate_email(email)
                    new_user = User(
                        username=username,
                        email=email,
                        first_name=first_name,
                        last_name=last_name,
                    )
                    validate_password(password, user=new_user)

                except ValidationError as error:
                    for message in error.messages:
                        messages.error(request, message)

                else:
                    User.objects.create_user(
                        username=username,
                        email=email,
                        first_name=first_name,
                        last_name=last_name,
                        password=password,
                    )

                    messages.success(
                        request,
                        "Account created successfully. You can now log in."
                    )
                    return redirect("login")

    return render(request, "signup.html")

def logout_view(request):
    logout(request)
    return redirect('landing')

def privacy_policy(request):
    return render(request, 'privacy_policy.html')

def terms_of_use(request):
    return render(request, 'terms_of_use.html')

@login_required
@require_POST
def like_post(request, pk):
    posts = get_object_or_404(Post, id=pk)

    like, created = Like.objects.get_or_create(
        user=request.user,
        post=posts
    )

    if not created:
        like.delete()
        liked = False
    else:
        liked = True

    return JsonResponse({
        'liked': liked,
        'like_count': posts.likes.count()
    })

def health_check(request):
    return HttpResponse("OK")