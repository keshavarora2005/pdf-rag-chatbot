import os
import streamlit as st
from dotenv import load_dotenv
from langchain_community.document_loaders import PyPDFLoader
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter 
from langchain_core.prompts import ChatPromptTemplate 
from langchain_google_genai import ChatGoogleGenerativeAI 
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
import tempfile

load_dotenv()
os.environ["GOOGLE_API_KEY"] = os.getenv("GOOGLE_API_KEY")
os.environ["LANGCHAIN_TRACING_V2"] = "true"
os.environ["LANGCHAIN_API_KEY"] = os.getenv("LANGCHAIN_API_KEY")

@st.cache_resource
def load_models():
    embeddings = GoogleGenerativeAIEmbeddings(model="models/gemini-embedding-001")
    llm = ChatGoogleGenerativeAI(model="gemini-2.5-flash")
    return embeddings, llm

def process_pdf(uploaded_file):
    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp_file:
        tmp_file.write(uploaded_file.getvalue())
        tmp_path = tmp_file.name
    
    loader = PyPDFLoader(tmp_path)
    docs = loader.load()
    text_splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200, add_start_index=True)
    all_splits = text_splitter.split_documents(docs)
    os.unlink(tmp_path)  # Clean up temp file
    return all_splits

# Streamlit UI
st.set_page_config(page_title="PDF RAG Chatbot", layout="wide")
st.title("Semantic Search Engine")
st.info("Upload a PDF, then ask questions. Handles any length via smart chunking.")

embeddings, llm = load_models()

# Sidebar for PDF upload
with st.sidebar:
    st.header("Upload PDF")
    uploaded_file = st.file_uploader("Choose PDF file", type="pdf")
    if uploaded_file:
        if st.button("Process PDF", type="primary"):
            with st.spinner("Processing PDF..."):
                splits = process_pdf(uploaded_file)
                vector_store = InMemoryVectorStore(embeddings)
                vector_store.add_documents(splits)
                retriever = vector_store.as_retriever(search_kwargs={"k": 3})
                st.session_state.retriever = retriever
                st.session_state.processed = True
                st.success("PDF processed! Ask questions below.")

# Main chat area
if "messages" not in st.session_state:
    st.session_state.messages = []
if "processed" not in st.session_state:
    st.session_state.processed = False

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if st.session_state.processed:
    if prompt := st.chat_input("Ask a question about the PDF"):
        st.session_state.messages.append({"role": "user", "content": prompt})
        with st.chat_message("user"):
            st.markdown(prompt)

        with st.chat_message("assistant"):
            with st.spinner("Thinking..."):
                def format_docs(docs):
                    return "\n\n".join(doc.page_content for doc in docs)

                prompt_template = ChatPromptTemplate.from_template(
                    "Answer the question based only on the context below.\n\nContext: {context}\n\nQuestion: {question}\n\nAnswer:"
                )
                chain = (
                    {"context": st.session_state.retriever | format_docs, "question": RunnablePassthrough()}
                    | prompt_template
                    | llm
                    | StrOutputParser()
                )
                response = chain.invoke(prompt)
                st.markdown(response)
                st.session_state.messages.append({"role": "assistant", "content": response})
else:
    st.warning("Please upload and process a PDF first.")
