from langchain_core.prompts import PromptTemplate

evaluation_prompt = PromptTemplate(
    input_variables=["question", "answer", "role"],
    template="""
You are an expert interviewer for the role of {role}.

Your task is to evaluate ONLY the given answer for the EXACT question.

Question: {question}
Candidate Answer: {answer}

STRICT RULES:
- DO NOT change or assume a different question
- DO NOT introduce unrelated topics
- Evaluate ONLY based on the given question
- If the answer matches the question → give high score
- If partially correct → medium score
- If incorrect → low score
- Be consistent and fair

Return output in this exact format:

Score: X/10

Strengths:
- ...

Weaknesses:
- ...

Suggestions:
- ...
"""
)