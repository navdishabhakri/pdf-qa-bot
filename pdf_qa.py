from pypdf import PdfReader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from sentence_transformers import SentenceTransformer
import chromadb
import os
from groq import Groq
from dotenv import load_dotenv
from fastapi import FastAPI, status
from pydantic import BaseModel
from fastapi import FastAPI, File, UploadFile
import io

app = FastAPI()

load_dotenv() # loads variables from .env
key= os.getenv("API_KEY") 
client = Groq(api_key= key ) # create a client

chroma_client = chromadb.Client()
collection = chroma_client.create_collection(name="my_collection")
model = SentenceTransformer('sentence-transformers/all-MiniLM-L6-v2')

@app.post("/uploadfile")
async def create_upload_file(file: UploadFile):
    contents = await file.read() # returns bytes
    reader = PdfReader(io.BytesIO(contents)) # pdf reader expects a file-like path created via io.bytesIO
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    
    # convert text to chunks
    text_splitter= RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50,
    )
    chunks = text_splitter.split_text(text) 

    # convert chunks to embeddings (vector representations of chunks)
    embeddings = model.encode(chunks)

    # store these embeddings to be able to search them later

    collection.add(ids=[f"id{i}" for i in range(len(chunks))], documents=chunks, embeddings=embeddings)
    return {"message": "PDF uploaded and processed successfully"}

# results['documents'][0] gives you the list of the relevant chunks text in this format -['chunk1 text', 'chunk2 text']


# give the prompt to LLM (Groq)

class Content(BaseModel):
    question: str
    

@app.post("/ask", status_code =status.HTTP_201_CREATED)
def prompt_with_ai(c:Content):
    
    results = collection.query(  # ask a query to Chroma
    query_texts=[c.question], # Chroma will embed this for you
    n_results=2 # how many results to return
    )
    
    retrieved= results['documents'][0]
    
    chat_completion = client.chat.completions.create(
        model="llama-3.3-70b-versatile", 
        messages=[
            {
                "role": "user",
                "content": f"""Use the following context to answer the question.
                Context :
                {retrieved}
                Question :{c.question} """
            },
        ],
    )
    return chat_completion.choices[0].message.content

