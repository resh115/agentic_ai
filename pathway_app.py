from langchain_text_splitters import CharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS

embeddings = OpenAIEmbeddings()
vector_store = None

def add_document(text: str):
    global vector_store
    splitter = CharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    chunks = splitter.split_text(text)

    if vector_store is None:
        vector_store = FAISS.from_texts(chunks, embeddings)
    else:
        vector_store.add_texts(chunks)

def query_vector_store(query: str):
    if vector_store is None:
        return "No documents uploaded."
    docs = vector_store.similarity_search(query, k=3)
    return "\n".join([doc.page_content for doc in docs])
