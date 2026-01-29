from pymongo import MongoClient

MONGO_URL = "mongodb+srv://nileshsoni0209:Q0mligaaLKA8S3Y9@cluster0.sirwr5v.mongodb.net/"

client = MongoClient(MONGO_URL)
db = client.task_manager_db