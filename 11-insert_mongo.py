from pymongo import MongoClient

client = MongoClient
mydb = client.dbposts
mycol = mydb.posts

post1 = {
    "titulo": "FastAPI",
    "categoria": "Backend",
    "level": "intermediário",
    "author": {
        "name": "Rebeka",
        "email": "rebeka@email.com"
    }
}

result = mycol.insert_one(post1)
print("Documento inserido com sucesso")