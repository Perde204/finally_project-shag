# recipes/services.py
from .db_connection import MongoDBClient

class RecipeService:
    """Бизнес-логика фильтрации и поиска блюд (Принцип S)"""
    
    def __init__(self):
        self.db = MongoDBClient.get_db()
        self.collection = self.db["recipes"]

    def get_catalog_data(self, category_id=None, search_query=None):
        query = {}
        if category_id:
            query["category_id"] = category_id
        if search_query:
            query["title"] = {"$regex": search_query, "$options": "i"}
            
        recipes = list(self.collection.find(query))
        for recipe in recipes:
            recipe["id"] = str(recipe["_id"])
        return recipes