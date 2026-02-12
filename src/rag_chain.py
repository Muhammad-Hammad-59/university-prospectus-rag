from langchain_openai import ChatOpenAI
from langchain_classic.chains import create_history_aware_retriever
from langchain_classic.chains.retrieval import create_retrieval_chain 
from langchain_classic.chains.combine_documents import create_stuff_documents_chain

from src.prompts import qa_prompt, contextualize_prompt
from src.config import OPENROUTER_API_KEY, BASE_URL, MODEL_NAME


def build_rag_chain(vectorstore):

    retriever = vectorstore.as_retriever(search_kwargs={"k": 8})

    llm = ChatOpenAI(
        model=MODEL_NAME,
        temperature=0.2,
        api_key=OPENROUTER_API_KEY,
        base_url=BASE_URL,
    )

    history_retriever = create_history_aware_retriever(
        llm=llm,
        retriever=retriever,
        prompt=contextualize_prompt
    )


    doc_chain = create_stuff_documents_chain(
        llm=llm,
        prompt=qa_prompt
    )
    
    rag_chain = create_retrieval_chain(
        history_retriever,
        doc_chain
    )

    return rag_chain
 