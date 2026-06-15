# recipes/auth_service.py
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from .db_connection import MongoDBClient

class UserAuthService:
    """Сервис отвечает за регистрацию и аутентификацию (Принцип S)"""

    @staticmethod
    def register_user(username, password):
        if User.objects.filter(username=username).exists():
            raise ValueError("Пользователь с таким именем уже существует")
        
        # Юзер для сессий
        django_user = User.objects.create_user(username=username, password=password)
        
        # Юзер для Монго (диеты, лайки, Каспи-фильтры)
        db = MongoDBClient.get_db()
        db["users"].insert_one({
            "django_id": django_user.id,
            "username": username,
            "favorites": []
        })
        return django_user

    @staticmethod
    def authenticate_user(username, password):
        return authenticate(username=username, password=password)