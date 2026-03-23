import json
import random
from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import FakeEmbeddings
from langchain_core.documents import Document


def load_data():
    with open("data/questions.json") as f:
        return json.load(f)


def create_vector_store():
    data = load_data()

    docs = []
    for item in data:
        text = f"{item['role']} {item['level']} {item['question']}"
        docs.append(Document(page_content=text, metadata=item))

    embeddings = FakeEmbeddings(size=1536)
    db = FAISS.from_documents(docs, embeddings)

    return db


def retrieve_question(db, role, level, asked_questions):
    query = f"{role} {level}"
    results = db.similarity_search(query, k=5)

    questions = [doc.metadata["question"] for doc in results]

    new_questions = [q for q in questions if q not in asked_questions]

    if not new_questions:
        new_questions = questions

    return random.choice(new_questions)


def generate_question(llm, role, level):
    prompt = f"""
    Generate ONE {level} level interview question for {role}.
    Only return the question.
    """
    return llm.invoke(prompt).content.strip()