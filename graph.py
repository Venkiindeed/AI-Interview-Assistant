from langgraph.graph import StateGraph
from typing import TypedDict
from rag import retrieve_question, create_vector_store, generate_question
from utils import get_llm
from prompts import evaluation_prompt
import random
import re

llm = get_llm()
db = create_vector_store()

class State(TypedDict):
    role: str
    level: str
    question: str
    answer: str
    feedback: str
    score: int
    asked_questions: list

# Extract score
def extract_score(feedback):
    match = re.search(r"(\d+)/10", feedback)
    if match:
        return int(match.group(1))
    return 5


def get_question(state):
    if "question" in state and state["question"]:
        return {}

    asked = state.get("asked_questions", [])

    if random.random() < 0.5:
        question = retrieve_question(
            db,
            state["role"],
            state["level"],
            asked
        )
        source = "RAG"
    else:
        question = generate_question(
            llm,
            state["role"],
            state["level"]
        )
        source = "LLM"

    return {"question": question, "source": source}


def evaluate(state):
    if "answer" not in state or state["answer"] == "":
        return {}

    prompt = evaluation_prompt.format(
        question=state["question"],
        answer=state["answer"],
        role=state["role"]
    )

    response = llm.invoke(prompt)
    feedback = response.content
    score = extract_score(feedback)

    return {"feedback": feedback, "score": score}


def update_level(state):
    if "score" not in state:
        return {}

    score = state["score"]

    if score >= 8:
        return {"level": "hard"}
    elif score >= 5:
        return {"level": "medium"}
    else:
        return {"level": "easy"}


builder = StateGraph(State)

builder.add_node("get_question", get_question)
builder.add_node("evaluate", evaluate)
builder.add_node("update_level", update_level)

builder.set_entry_point("get_question")

builder.add_edge("get_question", "evaluate")
builder.add_edge("evaluate", "update_level")

graph = builder.compile()