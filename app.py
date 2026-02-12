 

 










 




# import streamlit as st
# from langchain_core.messages import HumanMessage, AIMessage
# import json
# import os
# from pathlib import Path
# import shutil
# from src.ingest import parse_document, chunk_document
# from src.vectorstore import load_or_create_vectorstore
# from src.rag_chain import build_rag_chain
# from src.config import PDF_PATH, DB_DIR

# # ============= PERSISTENT STORAGE =============
# CHAT_HISTORY_FILE = Path(".chat_history.json")

# def load_chat_history():
#     if CHAT_HISTORY_FILE.exists():
#         try:
#             with open(CHAT_HISTORY_FILE, 'r') as f:
#                 data = json.load(f)
#                 for msg_data in data.get('chat_history', []):
#                     if msg_data['type'] == 'human':
#                         st.session_state.messages.append(
#                             HumanMessage(content=msg_data['content'])
#                         )
#                     else:
#                         st.session_state.messages.append(
#                             AIMessage(content=msg_data['content'])
#                         )
#         except:
#             pass

# def save_chat_history():
#     try:
#         history_data = []
#         for msg in st.session_state.messages:
#             history_data.append({
#                 'type': 'human' if isinstance(msg, HumanMessage) else 'ai',
#                 'content': msg.content
#             })
#         with open(CHAT_HISTORY_FILE, 'w') as f:
#             json.dump({'chat_history': history_data}, f)
#     except:
#         pass

# def reset_system():
#     st.session_state.messages = []
#     if CHAT_HISTORY_FILE.exists():
#         CHAT_HISTORY_FILE.unlink()
#     if os.path.exists(DB_DIR):
#         shutil.rmtree(DB_DIR)
#     if "rag_chain" in st.session_state:
#         del st.session_state.rag_chain
#     st.rerun()

# def clear_chat():
#     st.session_state.messages = []
#     if CHAT_HISTORY_FILE.exists():
#         CHAT_HISTORY_FILE.unlink()
#     st.rerun()
# # ==============================================

# # Page config
# st.set_page_config(
#     page_title="AI Assistant",
#     page_icon="🤖",
#     layout="centered"
# )

# # ============= CLEAN, GENERAL HEADER =============
# st.title("🎓 UET Mardan AI Academic Guide")
# st.caption("Ask anything about admissions, programs, and university details")
# st.divider()

# # ============= SESSION STATE INIT =============
# if "messages" not in st.session_state:
#     st.session_state.messages = []
#     load_chat_history()

# if "rag_chain" not in st.session_state:
#     with st.spinner("Loading knowledge base..."):
#         if os.path.exists(DB_DIR) and len(os.listdir(DB_DIR)) > 0:
#             vectorstore = load_or_create_vectorstore()
#         else:
#             markdown = parse_document(PDF_PATH)
#             docs = chunk_document(markdown)
#             vectorstore = load_or_create_vectorstore(docs)
#         st.session_state.rag_chain = build_rag_chain(vectorstore)

# # ============= CLEAN SIDEBAR =============
# with st.sidebar:
#     st.header("⚙️ Settings")
    
#     # System status
#     if os.path.exists(DB_DIR):
#         st.success("✅ System ready")
#     else:
#         st.warning("⚠️ Initializing system")
    
#     st.caption(f"💬 {len(st.session_state.messages) // 2} conversations")
#     st.divider()
    
#     # Simple controls
#     if st.button("🗑️ Clear conversation", use_container_width=True):
#         clear_chat()
    
#     if st.button("🔄 Reset system", use_container_width=True):
#         reset_system()
    
#     st.divider()
#     st.caption("Built with LangChain")

# # ============= WELCOME MESSAGE =============
# if len(st.session_state.messages) == 0:
#     st.info("👋 Hello! How can I help you today?")

# # ============= CHAT INTERFACE =============
# # Display messages
# for message in st.session_state.messages:
#     if isinstance(message, HumanMessage):
#         with st.chat_message("user"):
#             st.markdown(message.content)
#     else:
#         with st.chat_message("assistant"):
#             st.markdown(message.content)

# # Chat input
# if prompt := st.chat_input("Type your message here..."):
#     # Show user message
#     with st.chat_message("user"):
#         st.markdown(prompt)
#     st.session_state.messages.append(HumanMessage(content=prompt))
    
#     # Get response
#     with st.chat_message("assistant"):
#         with st.spinner(""):
#             response = st.session_state.rag_chain.invoke({
#                 "input": prompt,
#                 "chat_history": st.session_state.messages[:-1]
#             })
#             answer = response["answer"]
#             st.markdown(answer)
#             st.session_state.messages.append(AIMessage(content=answer))
    
#     save_chat_history()

# # Simple footer
# st.divider()
# st.caption("🤖 AI-powered assistant")








import streamlit as st
from langchain_core.messages import HumanMessage, AIMessage
import json
import os
from pathlib import Path
import shutil

from src.ingest import parse_document, chunk_document
from src.vectorstore import load_or_create_vectorstore
from src.rag_chain import build_rag_chain
from src.config import PDF_PATH, DB_DIR


# ==============================
# CONFIGURATION
# ==============================

CHAT_HISTORY_FILE = Path(".chat_history.json")


# ==============================
# CHAT HISTORY HANDLING
# ==============================

def load_chat_history():
    """Load chat history from disk into session state."""
    if not CHAT_HISTORY_FILE.exists():
        return

    try:
        with open(CHAT_HISTORY_FILE, "r") as f:
            data = json.load(f)

        for msg_data in data.get("chat_history", []):
            if msg_data["type"] == "human":
                st.session_state.messages.append(
                    HumanMessage(content=msg_data["content"])
                )
            else:
                st.session_state.messages.append(
                    AIMessage(content=msg_data["content"])
                )
    except Exception as e:
        st.warning("⚠️ Failed to load previous chat history.")


def save_chat_history():
    """Persist chat history to disk."""
    try:
        history_data = [
            {
                "type": "human" if isinstance(msg, HumanMessage) else "ai",
                "content": msg.content,
            }
            for msg in st.session_state.messages
        ]

        with open(CHAT_HISTORY_FILE, "w") as f:
            json.dump({"chat_history": history_data}, f)

    except Exception:
        st.warning("⚠️ Failed to save chat history.")


# ==============================
# SYSTEM CONTROLS
# ==============================

def clear_chat():
    """Clear only conversation history."""
    st.session_state.messages = []

    if CHAT_HISTORY_FILE.exists():
        CHAT_HISTORY_FILE.unlink()

    st.rerun()


def reset_system():
    """Fully reset the system including vector store."""
    st.session_state.messages = []

    if CHAT_HISTORY_FILE.exists():
        CHAT_HISTORY_FILE.unlink()

    if os.path.exists(DB_DIR):
        shutil.rmtree(DB_DIR)

    if "rag_chain" in st.session_state:
        del st.session_state.rag_chain

    st.rerun()


# ==============================
# PAGE CONFIG
# ==============================

st.set_page_config(
    page_title="UET Mardan AI Prospectus Guide",
    page_icon="🎓",
    layout="centered",
)

st.title("🎓 UET Mardan AI Prospectus Guide")
st.caption("An intelligent RAG-powered assistant for accurate academic information")
st.divider()


# ==============================
# SESSION STATE INITIALIZATION
# ==============================

if "messages" not in st.session_state:
    st.session_state.messages = []
    load_chat_history()

if "rag_chain" not in st.session_state:
    with st.spinner("🔄 Preparing knowledge base..."):

        # Check if vector store already exists
        vectorstore_exists = (
            os.path.exists(DB_DIR) and len(os.listdir(DB_DIR)) > 0
        )

        if vectorstore_exists:
            vectorstore = load_or_create_vectorstore()
        else:
            markdown = parse_document(PDF_PATH)
            docs = chunk_document(markdown)
            vectorstore = load_or_create_vectorstore(docs)

        st.session_state.rag_chain = build_rag_chain(vectorstore)



# ==============================
# SIDEBAR
# ==============================

with st.sidebar:
    st.header("⚙️ System Controls")

    vectorstore_ready = os.path.exists(DB_DIR) and len(os.listdir(DB_DIR)) > 0

    if vectorstore_ready:
        st.success("System Status: Ready")
    else:
        st.warning("System Status: Initializing")

    st.caption(f"Messages: {len(st.session_state.messages)}")
    st.divider()

    if st.button("🧹 Clear Conversation", use_container_width=True):
        clear_chat()

    if st.button("🔄 Reset Knowledge Base", use_container_width=True):
        reset_system()

    st.divider()
    st.caption("Built with Streamlit + LangChain")


# ==============================
# CHAT INTERFACE
# ==============================



# Display existing messages
for message in st.session_state.messages:
    role = "user" if isinstance(message, HumanMessage) else "assistant"

    with st.chat_message(role):
        st.markdown(message.content)


# Handle new user input
if prompt := st.chat_input("Type your question here..."):

    # Show user message
    with st.chat_message("user"):
        st.markdown(prompt)

    st.session_state.messages.append(HumanMessage(content=prompt))

    # Generate response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):

            response = st.session_state.rag_chain.invoke(
                {
                    "input": prompt,
                    "chat_history": st.session_state.messages[:-1],
                }
            )

            answer = response["answer"]

            st.markdown(answer)
            st.session_state.messages.append(AIMessage(content=answer))

    save_chat_history()



if not st.session_state.messages and len(st.session_state.messages) == 0:
    st.info("👋 Welcome! Ask me anything about UET Mardan.")
 
# ==============================
# FOOTER
# ==============================

st.divider()
st.caption(
    "© 2026 UET Mardan AI Prospectus Guide | Retrieval-Augmented Generation (RAG) System"
)
