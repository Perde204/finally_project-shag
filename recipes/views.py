# recipes/views.py
from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from .db_connection import MongoDBClient  # Импортируем класс вместо несуществующей функции

def register_view(request):
    """Регистрация пользователя"""
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('dashboard')
    else:
        form = UserCreationForm()
    return render(request, 'auth/register.html', {'form': form})

def login_view(request):
    """Авторизация пользователя"""
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(username=username, password=password)
            if user is not None:
                login(request, user)
                return redirect('dashboard')
    else:
        form = AuthenticationForm()
    return render(request, 'auth/login.html', {'form': form})

def logout_view(request):
    """Выход из аккаунта"""
    logout(request)
    return redirect('login')

@login_required(login_url='login')
def dashboard_view(request):
    """Главная панель со списком рецептов из MongoDB"""
    db = MongoDBClient.get_db()  # Вызываем метод класса
    recipes_collection = db["recipes"]

    # Проверяем, есть ли рецепты в базе. Если пусто — заполняем базу дефолтными (первичный сидинг)
    if recipes_collection.count_documents({}) == 0:
        initial_recipes = [
            {
                "title": "Пышные сырники со сметаной",
                "cookingTime": 25,
                "image_url": "https://images.unsplash.com/photo-1546069901-ba9599a7e63c?q=80&w=600&auto=format&fit=crop"
            },
            {
                "title": "Домашний наваристый борщ",
                "cookingTime": 60,
                "image_url": "https://images.unsplash.com/photo-1547592180-85f173990554?q=80&w=600&auto=format&fit=crop"
            },
            {
                "title": "Сочный стейк Рибай с розмарином",
                "cookingTime": 20,
                "image_url": "https://images.unsplash.com/photo-1544025162-d76694265947?q=80&w=600&auto=format&fit=crop"
            },
            {
                "title": "Шоколадный фондан с мороженым",
                "cookingTime": 15,
                "image_url": "https://images.unsplash.com/photo-1606313564200-e75d5e30476c?q=80&w=600&auto=format&fit=crop"
            }
        ]
        recipes_collection.insert_many(initial_recipes)

    # Извлекаем все рецепты из MongoDB для передачи в HTML-шаблон
    recipes_cursor = recipes_collection.find({})
    recipes_list = []
    for recipe in recipes_cursor:
        recipes_list.append({
            "title": recipe.get("title"),
            "cookingTime": recipe.get("cookingTime"),
            "image_url": recipe.get("image_url", "https://images.unsplash.com/photo-1495521821757-a1efb6729352?q=80&w=600&auto=format&fit=crop")
        })

    return render(request, 'main_dashboard.html', {'recipes': recipes_list})