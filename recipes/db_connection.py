# recipes/db_connection.py
import pymongo

class MongoDBClient:
    """Отвечает ТОЛЬКО за инициализацию подключения к MongoDB (Принцип S)"""
    _client = None

    @classmethod
    def get_db(cls):
        if cls._client is None:
            cls._client = pymongo.MongoClient(
                host="localhost",
                port=27018,  # И здесь тоже ставим 27018
                username="admin",
                password="supersecretpassword",
                authSource="admin"
            )
        return cls._client["smart_recipe_db"]