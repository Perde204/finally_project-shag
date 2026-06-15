# recipes/db_connection.py
import pymongo

def get_db():
    # Подключаемся к твоей локальной MongoDB на порт 27018
    client = pymongo.MongoClient("mongodb://localhost:27018/")
    # Название базы данных
    db = client["foodproject_db"]
    return db