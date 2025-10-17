from pymongo import MongoClient
from pprint import pprint

client = MongoClient()
mydb = client.dbposts
mycol = mydb.posts

result = mycol.find() #retorna todos 
print(result)

for r in result:
    pprint(r)
