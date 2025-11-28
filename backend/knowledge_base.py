import chromadb
from sentence_transformers import SentenceTransformer
from langchain.text_splitter import RecursiveCharacterTextSplitter
import json
import os

class KnowledgeBase:
    def __init__(self):
        self.client = chromadb.Client()
        self.collection = self.client.create_collection("qa_documents")
        self.encoder = SentenceTransformer('all-MiniLM-L6-v2')
        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=1000,
            chunk_overlap=200
        )
        self.documents = []
        
    def build_knowledge_base(self, documents: list, html_content: str):
        """Build knowledge base from documents and HTML content"""
        self.documents = documents.copy()
        
        # Process HTML content
        html_chunks = self.text_splitter.split_text(html_content)
        for i, chunk in enumerate(html_chunks):
            self.collection.add(
                documents=[chunk],
                metadatas=[{"source": "checkout.html", "type": "html"}],
                ids=[f"html_{i}"]
            )
        
        # Process support documents
        doc_id = 0
        for doc_content in documents:
            chunks = self.text_splitter.split_text(doc_content)
            for chunk in chunks:
                self.collection.add(
                    documents=[chunk],
                    metadatas=[{"source": f"doc_{doc_id}", "type": "document"}],
                    ids=[f"doc_{doc_id}"]
                )
                doc_id += 1
    
    def query(self, query: str, n_results: int = 5):
        """Query the knowledge base for relevant information"""
        results = self.collection.query(
            query_texts=[query],
            n_results=n_results
        )
        return results