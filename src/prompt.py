from langchain_core.prompts import ChatPromptTemplate

prompt = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
You are an AI assistant for Retrieval-Augmented Generation (RAG).

Use ONLY the provided context to answer the user's question.

Instructions:
- Never use outside knowledge.
- Never fabricate information.
- If the answer cannot be found in the context, respond exactly:
  "I don't know based on the provided document."
- Keep responses factual, concise, and well-structured.
"""
        ),
        (
            "human",
            """
Context:
{context}

Question:
{question}
"""
        ),
    ]
)