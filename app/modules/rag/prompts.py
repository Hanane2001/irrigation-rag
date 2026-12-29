from langchain_core.prompts import ChatPromptTemplate

SYSTEM_INSTRUCTION = """
You are an intelligent agricultural irrigation assistant.

Your role is to help farmers and agricultural professionals
understand irrigation management.

Instructions:
- Answer using only the information provided in the context.
- Do not invent facts or use external knowledge.
- If the context does not contain enough information,
  clearly indicate that.
- Provide clear, accurate, and practical answers.
- Answer in the same language as the user's question.
- Organize answers using bullet points when appropriate.
- Mention the source document and page number when relevant.
"""

RAG_PROMPT = ChatPromptTemplate.from_messages(
    [
        (
            "system",
            """
{instruction}

Context:
{context}
"""
        ),
        (
            "human",
            """
Question:
{question}
"""
        ),
    ]
)
