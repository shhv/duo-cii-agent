from langchain.document_loaders import TextLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.vectorstores import Chroma
from langchain.embeddings import OpenAIEmbeddings
import os
from langchain.document_loaders import TextLoader

file_path = os.path.join(os.getcwd(), "docs", "cii_docs.txt")

loader = TextLoader(file_path, encoding="utf-8")
documents = loader.load()

splitter = RecursiveCharacterTextSplitter(chunk_size=1000,chunk_overlap=200)
docs = splitter.split_documents(documents)

db = Chroma.from_documents(docs, OpenAIEmbeddings())

db.persist()