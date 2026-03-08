from langchain.chat_models import ChatOpenAI
from langchain.chains import RetrievalQA
from langchain.vectorstores import Chroma
from langchain.embeddings import OpenAIEmbeddings

db = Chroma(persist_directory="./chroma",embedding_function=OpenAIEmbeddings())

retriever = db.as_retriever()

llm = ChatOpenAI(model="gpt-4o")

qa = RetrievalQA.from_chain_type(
    llm=llm,
    retriever=retriever
)

while True:
    question = input("Ask question: ")
    answer = qa.run(question)
    print(answer)