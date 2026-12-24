
import ollama


class RAGEngine:

    def __init__(self, vector_store, embedding_engine):
        self.vector_store = vector_store
        self.embedding_engine = embedding_engine

        self.model_name = "qwen2.5:0.5b"

    def ask(self, question):

        query_embedding = (
            self.embedding_engine.generate_embeddings(
                [question]
            )[0]
        )

        results = self.vector_store.search(
            query_embedding,
            top_k=5
        )

        if not results:
            return "No relevant document information found."

        context = ""

        for result in results:

            document = result["document"]

            context += (
                f"\nPage: {document['page']}\n"
                f"Content: {document['text']}\n"
            )

        prompt = f"""
You are an intelligent document assistant.

Answer the user's question using the provided
document context.

If the answer is not present in the context,
clearly say that the document does not provide
the required information.

Do not invent facts.

DOCUMENT CONTEXT:
{context}

USER QUESTION:
{question}

Provide a clear and accurate answer.
Mention the relevant page numbers.
"""

        response = ollama.chat(
            model=self.model_name,
            messages=[
                {
                    "role": "user",
                    "content": prompt
                }
            ]
        )

        return response["message"]["content"]
