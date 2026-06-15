# seed_db.py
import pymongo

def seed_database():
    try:
        # Подключаемся к MongoDB в Докере
        client = pymongo.MongoClient(
            host="localhost",
            port=27018,  # Переключили на новый порт
            username="admin",
            password="supersecretpassword",
            authSource="admin"
        )
        db = client["smart_recipe_db"]
        collection = db["recipes"]

        # Очищаем старые данные, чтобы они не дублировались
        collection.delete_many({})

        # Наш стартовый каталог блюд
        test_recipes = [
            {
                "title": "Пышные сырники со сметаной",
                "category_id": "breakfast",
                "cookingTime": 20,
                "image_url": "https://images.unsplash.com/photo-1541532713592-79a0317b6b77?auto=format&fit=crop&w=600&q=80"
            },
            {
                "title": "Домашний наваристый борщ",
                "category_id": "soup",
                "cookingTime": 60,
                "image_url": "https://images.unsplash.com/photo-1547592180-85f173990554?auto=format&fit=crop&w=600&q=80"
            },
            {
                "title": "Сочный стейк Рибай с розмарином",
                "category_id": "main",
                "cookingTime": 15,
                "image_url": "https://images.unsplash.com/photo-1544025162-d76694265947?auto=format&fit=crop&w=600&q=80"
            },
            {
                "title": "Шоколадный фондан с мороженым",
                "category_id": "dessert",
                "cookingTime": 25,
                "image_url": "https://images.unsplash.com/photo-1606313564200-e75d5e30476c?auto=format&fit=crop&w=600&q=80"
            }
        ]

        # Забиваем данные в Монго
        collection.insert_many(test_recipes)
        print("🎉 База успешно забита рецептами! Проверяй сайт.")
        
    except Exception as e:
        print(f"❌ Ошибка подключения к базе: {e}")
        print("Убедись, что Docker Desktop запущен и контейнеры работают!")

if __name__ == "__main__":
    seed_database()