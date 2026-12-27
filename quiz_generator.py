from langchain_core.output_parsers import StrOutputParser

from prompts import ANSWER_PROMPT, QUESTION_PROMPT


class QuizGenerator:
    """Generates a quiz question and answer for a topic."""

    def __init__(self, llm):
        self.llm = llm
        self.question_chain = QUESTION_PROMPT | self.llm | StrOutputParser()
        self.answer_chain = ANSWER_PROMPT | self.llm | StrOutputParser()

    def generate(self, topic):
        question = self.question_chain.invoke({"topic": topic})
        answer = self.answer_chain.invoke({"question": question})

        return {"question": question, "answer": answer}
