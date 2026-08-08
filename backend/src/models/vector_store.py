import os
from langchain_chroma import Chroma
from src.config import CHROMA_DB_PATH

class VectorStore:
    def __init__(self, collection_name: str = "sui_an_memory"):
        os.makedirs(CHROMA_DB_PATH, exist_ok=True)
        self.collection_name = collection_name
        self.vector_store = Chroma(
            collection_name=collection_name,
            persist_directory=CHROMA_DB_PATH
        )

    def add_text(self, text: str, metadata: dict = None):
        self.vector_store.add_texts(texts=[text], metadatas=[metadata] if metadata else [{}])

    def search(self, query: str, k: int = 5, user_id: int = None) -> list:
        """
        搜索相关记忆
        
        Args:
            query: 查询文本
            k: 返回结果数量
            user_id: 用户ID，如果指定则只搜索该用户的记忆
        """
        if user_id is not None:
            results = self.vector_store.similarity_search_with_score(
                query=query, 
                k=k,
                filter={"user_id": user_id}
            )
        else:
            results = self.vector_store.similarity_search_with_score(query=query, k=k)
        
        return [{"content": doc.page_content, "metadata": doc.metadata, "score": score} for doc, score in results]

    def delete_collection(self):
        self.vector_store.delete_collection()

memory_store = VectorStore()
