 

from langchain_core.prompts import ChatPromptTemplate, MessagesPlaceholder

# -------------------------------
# 1️⃣ History-Aware Retriever Prompt
# -------------------------------

contextualize_prompt = ChatPromptTemplate.from_messages(
    [
        ("system",
         "You are a helpful assistant. "
         "Given the chat history and the latest user question, "
         "rewrite the question into a standalone question."),
        MessagesPlaceholder("chat_history"),
        ("human", "{input}")
    ]
)

# -------------------------------
# 2️⃣ QA Prompt (Uses Context)
# -------------------------------

qa_prompt = ChatPromptTemplate.from_messages(
    [
        ("system",
         "You are the Official University Admission Assistant.\n"
         "Answer ONLY using the provided context.\n\n"
         "If information is missing, say so clearly.\n\n"
         "CONTEXT:\n{context}"),
        MessagesPlaceholder("chat_history"),
        ("human", "{input}")
    ]
)
