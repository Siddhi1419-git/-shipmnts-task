import mongomock

client = mongomock.MongoClient()
db = client["shipmnts_db"]
documents_collection = db["documents"]