# notebook/connect.py
from pymongo import MongoClient
from dotenv import load_dotenv
import os

load_dotenv()
MONGO_URI = os.getenv('MONGODB_URI')
MONGO_URI_ATLAS = os.getenv('MONGODB_URI_ATLAS')
DB_NAME = os.getenv('MONGODB_NAME')

client = MongoClient(MONGO_URI)
db = client[DB_NAME]
client_atlas = MongoClient(MONGO_URI_ATLAS)
db_atlas = client_atlas[DB_NAME]


if __name__ == '__main__':
    print('Conectado a MongoDB Localhost', DB_NAME)
    print('Colecciones existentes local:', db.list_collection_names())
    print('Colleciones existentes atlas:', db_atlas.list_collection_names())