import chromadb

class KnowledgeAgent:

    def search(self, query):

        client = chromadb.PersistentClient(
            path="knowledge_db"
        )

        collection = client.get_or_create_collection(
            name="eduverse"
        )

        result = collection.query(
            query_texts=[query],
            n_results=2
        )

        return result