from langchain.embeddings import HuggingFaceBgeEmbeddings
from langchain.document_loaders import PyPDFLoader, DirectoryLoader
from langchain.vectorstores import Chroma
from langchain_groq import ChatGroq
from langchain.chains import RetrievalQA
from langchain.prompts import PromptTemplate
from langchain.text_splitter import RecursiveCharacterTextSplitter
import os

# Initialize Language Model
def initialize_llm():
    llm = ChatGroq(
        temperature=0,
        groq_api_key="GROQ_API_KEY",
        model_name="llama-3.3-70b-versatile"
    )
    return llm

# Create or load the vector database
def create_or_load_vector_db():
    db_path = "./chroma_db"

    if not os.path.exists(db_path):
        loader = DirectoryLoader("./data/", glob="*.pdf", loader_cls=PyPDFLoader)
        documents = loader.load()
        text_splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
        texts = text_splitter.split_documents(documents)
        embeddings = HuggingFaceBgeEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
        vector_db = Chroma.from_documents(texts, embeddings, persist_directory=db_path)
        vector_db.persist()
        print("ChromaDB created and data saved")
    else:
        embeddings = HuggingFaceBgeEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
        vector_db = Chroma(persist_directory=db_path, embedding_function=embeddings)

    return vector_db

# Set up the chatbot pipeline
def setup_qa_chain():
    llm = initialize_llm()
    vector_db = create_or_load_vector_db()
    retriever = vector_db.as_retriever()

    # Short, culturally sensitive, and India-specific responses
    prompt_templates = """You are a mental health chatbot for users in India. 
    Provide short, empathetic, and culturally appropriate responses. 
    If urgent, suggest **Indian helplines** like iCall (9152987821) or Vandrevala Foundation (9999 666 555). 
    Keep replies supportive without overwhelming details.

    Context: {context}
    User: {question}
    Chatbot:"""
    
    PROMPT = PromptTemplate(template=prompt_templates, input_variables=['context', 'question'])

    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        chain_type="stuff",
        retriever=retriever,
        chain_type_kwargs={"prompt": PROMPT}
    )
    return qa_chain

qa_chain = setup_qa_chain()

# Function to get chatbot response
def get_response(user_query):
    return qa_chain.run(user_query)
