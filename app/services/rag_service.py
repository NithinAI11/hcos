# ===== File: app/services/rag_service.py =====
import uuid
from typing import List, Dict, Any
from qdrant_client import QdrantClient
from qdrant_client.http.models import Distance, VectorParams, PointStruct, Filter, FieldCondition, MatchValue
from sentence_transformers import SentenceTransformer, CrossEncoder
from app.core.logger import logger

class AdvancedRAGService:
    def __init__(self):
        logger.info("Initializing Enterprise RAG Engine (Qdrant + Cross-Encoder)...")
        self.encoder = SentenceTransformer('all-MiniLM-L6-v2')
        self.reranker = CrossEncoder('cross-encoder/ms-marco-MiniLM-L-6-v2')
        
        self.qdrant = QdrantClient(":memory:")
        self.collection_name = "hcos_medical_knowledge"
        
        self.qdrant.recreate_collection(
            collection_name=self.collection_name,
            vectors_config=VectorParams(size=384, distance=Distance.COSINE)
        )

    def index_document(self, chunks: List[Dict[str, Any]], source_type: str, patient_id: str):
        if not chunks: return
        
        logger.info(f"Vectorizing {len(chunks)} chunks for {source_type}...")
        
        # Batch Encode Text to prevent Out Of Memory and payload limit errors on large PDFs
        batch_size = 64
        for i in range(0, len(chunks), batch_size):
            batch_chunks = chunks[i:i+batch_size]
            text_chunks = [c["text"] for c in batch_chunks]
            
            # Convert texts to vector embeddings
            embeddings = self.encoder.encode(text_chunks).astype('float32')
            
            points =[]
            for j, c in enumerate(batch_chunks):
                points.append(
                    PointStruct(
                        id=str(uuid.uuid4()),
                        vector=embeddings[j].tolist(),
                        payload={
                            "patient_id": patient_id,
                            "source_type": source_type,
                            "source_name": c.get("source", "Unknown Document"),
                            "page_number": c.get("page", 1),
                            "content": c["text"]
                        }
                    )
                )
            
            # Upsert directly into Qdrant iteratively
            self.qdrant.upsert(
                collection_name=self.collection_name,
                points=points
            )
            
        logger.info(f"✅ Successfully stored {len(chunks)} vectors in Qdrant for Tag: {patient_id}")
        
    def retrieve(self, query: str, patient_id: str, top_k: int = 5) -> List[Dict[str, Any]]:
        query_filter = Filter(
            should=[
                FieldCondition(key="patient_id", match=MatchValue(value=patient_id)),
                FieldCondition(key="patient_id", match=MatchValue(value="GLOBAL_GUIDELINE"))
            ]
        )
        
        query_vector = self.encoder.encode([query])[0].tolist()
        
        search_result = self.qdrant.search(
            collection_name=self.collection_name,
            query_vector=query_vector,
            query_filter=query_filter,
            limit=top_k * 6
        )
        
        if not search_result:
            return []
            
        candidates =[hit.payload["content"] for hit in search_result]
        cross_inputs = [[query, doc] for doc in candidates]
        cross_scores = self.reranker.predict(cross_inputs)
        
        ranked_results = sorted(zip(search_result, cross_scores), key=lambda x: x[1], reverse=True)
        
        final_output =[]
        for hit, score in ranked_results[:top_k]:
            payload = hit.payload
            snippet_with_citation = f"[Source: {payload['source_name']}, Page: {payload['page_number']}]\n{payload['content']}"
            
            final_output.append({
                "chunk_id": str(hit.id),
                "type": payload["source_type"],
                "snippet": snippet_with_citation,
                "confidence": round(float(score), 4)
            })
            
        return final_output

rag_service = AdvancedRAGService()