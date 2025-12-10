from elasticsearch import Elasticsearch

es = Elasticsearch("http://elasticsearch:9200")

def add_to_db(text:str, embedding:list):
    doc = {
    "review_text": text,
    "embedding": embedding
    }
    es.index(index="reviews", document=doc)
